/* Transient energy / scalar transport on a structured polar (r, theta, z) grid using a frozen, steady velocity field
   computed in the frame rotating with the anchor (OpenFOAM SRFSimpleFoam face fluxes, mapped to the grid).
   Finite volume, explicit Euler, second-order TVD (van Leer limiter) convection, central diffusion,
   divergence correction term (-phi * sum of face fluxes) so continuity errors in the frozen field add no heat.
   Two modes:
     mode 0 FEED: scalar s = undissolved oxidant (mol/m3) fed at a zone that turns at -Omega in this frame,
                  dissolves first-order (time constant tau), releasing dH (J/mol) as heat; T in degC.
     mode 1 QUENCH: ca = acid-solution mass per volume (kg/m3) poured in at a zone; E = enthalpy per volume (J/m3,
                  relative to the unmixed components at 0 C); water mass per volume cw uniform and constant;
                  T from a lookup T(y, h) supplied as tables q_mix(y) and cp(y).
   Walls: Robin cooling U*(T - Tj) on cells adjacent to the outer and bottom walls; all else adiabatic, no flux.
   Input: one binary file written by energy.py (layout documented there). Output: time series + snapshots.
   Build: gcc -O3 -march=native -o energy energy.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

static int NR, NT, NZ, N;
#define ID(i,j,k) ((k)*NT*NR + (j)*NR + (i))

static double vl(double r) { return (r > 0) ? 2.0 * r / (1.0 + r) : 0.0; }   /* van Leer */

/* face value on face between upstream cell u (value cu), with upstream-upstream uu and downstream d */
static inline double tvd(double cuu, double cu, double cd) {
    double den = cd - cu;
    if (fabs(den) < 1e-300) return cu;
    double r = (cu - cuu) / den;
    return cu + 0.5 * vl(r) * den;
}

static double *rd(FILE *f, long n) { double *a = malloc(n * sizeof(double)); if (fread(a, sizeof(double), n, f) != (size_t)n) { fprintf(stderr, "short read\n"); exit(2); } return a; }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: energy in.bin out_prefix\n"); return 1; }
    FILE *f = fopen(argv[1], "rb"); if (!f) return 1;
    int hdr[4]; if (fread(hdr, sizeof(int), 4, f) != 4) return 2;
    NR = hdr[0]; NT = hdr[1]; NZ = hdr[2]; int mode = hdr[3]; N = NR * NT * NZ;
    double *par = rd(f, 32);
    double dt = par[0], tend = par[1], omega = par[2], rho = par[3], cpv = par[4], kmol = par[5];
    double Uw = par[6], Tj = par[7], T0 = par[8], dH = par[9], tau = par[10], feed_rate = par[11];
    double t_feed_on = par[12], t_feed_off = par[13], th0 = par[14], snap_dt = par[15], ts_dt = par[16];
    double cw = par[17], T_in = par[18], cp_in = par[19], prt = par[20];
    double zr = par[21], zth_w = par[22], zz0 = par[23], zz1 = par[24];   /* feed zone: centre radius, angular half-width (rad), z range */
    double zr_w = par[25];                                                 /* feed zone radial half-width */
    double safe_T = par[26], hotT = par[27], acid_rich_y = par[28];
    double *V = rd(f, N), *rc = rd(f, NR), *thc = rd(f, NT), *zc = rd(f, NZ);
    double *Fr = rd(f, (long)(NR + 1) * NT * NZ), *Ft = rd(f, (long)NR * NT * NZ), *Fz = rd(f, (long)NR * NT * (NZ + 1));
    double *Dr = rd(f, (long)(NR + 1) * NT * NZ), *Dt = rd(f, (long)NR * NT * NZ), *Dz = rd(f, (long)NR * NT * (NZ + 1));
    double *Aw = rd(f, N);                 /* cooled wall area per cell (m2) */
    double *alpha_t = rd(f, N);            /* turbulent thermal diffusivity per cell (m2/s) */
    int ntab = 0; double *tab_y = NULL, *tab_q = NULL, *tab_cp = NULL;
    if (mode == 1) { double nt; if (fread(&nt, sizeof(double), 1, f) != 1) return 2; ntab = (int)nt;
        tab_y = rd(f, ntab); tab_q = rd(f, ntab); tab_cp = rd(f, ntab); }
    fclose(f);
    (void)thc; (void)zc; (void)alpha_t;
    /* Dr/Dt/Dz are diffusion conductances (area/distance) with the diffusivity already included, m3/s */
    double *a = calloc(N, sizeof(double)), *b = calloc(N, sizeof(double));   /* mode0: a=T, b=s ; mode1: a=E, b=ca */
    double *na = calloc(N, sizeof(double)), *nb = calloc(N, sizeof(double));
    double *T = calloc(N, sizeof(double));
    double Vtot = 0; for (int c = 0; c < N; c++) Vtot += V[c];
    if (mode == 0) for (int c = 0; c < N; c++) { a[c] = T0; b[c] = 0; }
    else for (int c = 0; c < N; c++) { b[c] = 0; a[c] = cw * tab_cp[0] * T0; }
    /* divergence of the frozen flux per cell (for the correction term) */
    double *divF = calloc(N, sizeof(double));
    for (int k = 0; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 0; i < NR; i++) {
        int c = ID(i, j, k), jp = (j + 1) % NT;
        double d = Fr[(k * NT + j) * (NR + 1) + i + 1] - Fr[(k * NT + j) * (NR + 1) + i]
                 + Ft[c] - Ft[ID(i, (j - 1 + NT) % NT, k)]
                 + Fz[((k + 1) * NT + j) * NR + i] - Fz[(k * NT + j) * NR + i];
        divF[c] = d; (void)jp;
    }
    char fn[512]; snprintf(fn, sizeof fn, "%s_ts.csv", argv[2]); FILE *ts = fopen(fn, "w");
    if (mode == 0) fprintf(ts, "t,T_mean,T_max,r_max,th_max,z_max,s_total_mol,heat_released_J,heat_removed_J,vol_frac_above_safe\n");
    else fprintf(ts, "t,T_mean,T_max,y_mean,acid_kg,E_J,heat_removed_J,vol_frac_above_hot,vol_frac_acidrich_above_safe,T_max_acidrich\n");
    snprintf(fn, sizeof fn, "%s_snap.bin", argv[2]); FILE *sp = fopen(fn, "wb");
    long nsteps = (long)ceil(tend / dt);
    double next_snap = 0, next_ts = 0, released = 0, removed = 0, fed = 0;
    /* feed zone membership is evaluated each step (zone turns at -omega) */
    double *src = calloc(N, sizeof(double));
    for (long it = 0; it <= nsteps; it++) {
        double t = it * dt;
        /* temperature field */
        if (mode == 0) memcpy(T, a, N * sizeof(double));
        else {
            for (int c = 0; c < N; c++) {
                double m = cw + b[c]; double y = b[c] / m; double h = a[c] / m;
                /* linear lookup in y */
                double x = y * (ntab - 1); int i0 = (int)x; if (i0 >= ntab - 1) i0 = ntab - 2; if (i0 < 0) i0 = 0;
                double fr = x - i0; double q = tab_q[i0] * (1 - fr) + tab_q[i0 + 1] * fr; double cp = tab_cp[i0] * (1 - fr) + tab_cp[i0 + 1] * fr;
                T[c] = (h + q) / cp;
            }
        }
        if (t >= next_ts - 1e-12) {
            double Tm = 0, Tmx = -1e9, ex = 0, ym = 0, mt = 0, acid = 0, Etot = 0, hotv = 0, arv = 0, Tar = -1e9; int cm = 0;
            for (int c = 0; c < N; c++) {
                if (mode == 0) { Tm += T[c] * V[c]; acid += b[c] * V[c]; if (T[c] > safe_T) ex += V[c]; }
                else { double m = cw + b[c]; Tm += T[c] * V[c] * m; mt += m * V[c]; ym += b[c] * V[c]; acid += b[c] * V[c]; Etot += a[c] * V[c];
                       if (T[c] > hotT) hotv += V[c]; double y = b[c] / m; if (y > acid_rich_y) { if (T[c] > safe_T) arv += V[c]; if (T[c] > Tar) Tar = T[c]; } }
                if (T[c] > Tmx) { Tmx = T[c]; cm = c; }
            }
            int ci = cm % NR, cj = (cm / NR) % NT, ck = cm / (NR * NT);
            if (mode == 0) fprintf(ts, "%.4f,%.5f,%.5f,%.5f,%.5f,%.5f,%.6e,%.6e,%.6e,%.6e\n", t, Tm / Vtot, Tmx, rc[ci], thc[cj], zc[ck], acid, released, removed, ex / Vtot);
            else fprintf(ts, "%.4f,%.5f,%.5f,%.6f,%.6e,%.6e,%.6e,%.6e,%.6e,%.5f\n", t, Tm / mt, Tmx, ym / mt, acid, Etot, removed, hotv / Vtot, arv / Vtot, Tar);
            next_ts += ts_dt;
        }
        if (snap_dt > 0 && t >= next_snap - 1e-12) {
            fwrite(&t, sizeof(double), 1, sp); fwrite(T, sizeof(double), N, sp);
            if (mode == 1) { for (int c = 0; c < N; c++) nb[c] = b[c] / (cw + b[c]); fwrite(nb, sizeof(double), N, sp); }
            else fwrite(b, sizeof(double), N, sp);
            next_snap += snap_dt;
        }
        if (it == nsteps) break;
        /* source zone */
        int on = (t >= t_feed_on && t < t_feed_off);
        double thz = th0 - omega * t;
        double zv = 0;
        if (on) {
            for (int k = 0; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 0; i < NR; i++) {
                int c = ID(i, j, k); src[c] = 0;
                if (zc[k] < zz0 || zc[k] > zz1 || fabs(rc[i] - zr) > zr_w) continue;
                double d = fmod(thc[j] - thz, 2 * M_PI); if (d > M_PI) d -= 2 * M_PI; if (d < -M_PI) d += 2 * M_PI;
                if (fabs(d) <= zth_w) { src[c] = 1; zv += V[c]; }
            }
            if (zv <= 0) { /* zone smaller than a cell: nearest cell */
                int bi = 0, bj = 0, bk = NZ - 1; double bd = 1e9;
                for (int i = 0; i < NR; i++) if (fabs(rc[i] - zr) < bd) { bd = fabs(rc[i] - zr); bi = i; }
                bd = 1e9; for (int j = 0; j < NT; j++) { double d = fabs(fmod(thc[j] - thz + 3 * M_PI, 2 * M_PI) - M_PI); if (d < bd) { bd = d; bj = j; } }
                src[ID(bi, bj, bk)] = 1; zv = V[ID(bi, bj, bk)];
            }
        }
        /* fluxes */
        for (int q = 0; q < 2; q++) {
            double *phi = q ? b : a, *out = q ? nb : na;
            for (int c = 0; c < N; c++) out[c] = 0;
            /* radial faces */
            for (int k = 0; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 1; i < NR; i++) {
                double F = Fr[(k * NT + j) * (NR + 1) + i], D = Dr[(k * NT + j) * (NR + 1) + i];
                int cl = ID(i - 1, j, k), cr = ID(i, j, k); double fv;
                if (F >= 0) fv = tvd(i >= 2 ? phi[ID(i - 2, j, k)] : phi[cl], phi[cl], phi[cr]);
                else fv = tvd(i + 1 < NR ? phi[ID(i + 1, j, k)] : phi[cr], phi[cr], phi[cl]);
                double flx = F * fv - D * (phi[cr] - phi[cl]);
                out[cl] -= flx; out[cr] += flx;
            }
            /* theta faces: Ft[c] is the face between (i,j) and (i,j+1); zero F and D on anchor baffles */
            for (int k = 0; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 0; i < NR; i++) {
                int c = ID(i, j, k); double F = Ft[c], D = Dt[c];
                if (F == 0 && D == 0) continue;
                int jp = (j + 1) % NT, jm = (j - 1 + NT) % NT, jpp = (j + 2) % NT;
                int cl = c, cr = ID(i, jp, k); double fv;
                if (F >= 0) fv = tvd(phi[ID(i, jm, k)], phi[cl], phi[cr]);
                else fv = tvd(phi[ID(i, jpp, k)], phi[cr], phi[cl]);
                double flx = F * fv - D * (phi[cr] - phi[cl]);
                out[cl] -= flx; out[cr] += flx;
            }
            /* axial faces */
            for (int k = 1; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 0; i < NR; i++) {
                double F = Fz[(k * NT + j) * NR + i], D = Dz[(k * NT + j) * NR + i];
                int cl = ID(i, j, k - 1), cr = ID(i, j, k); double fv;
                if (F >= 0) fv = tvd(k >= 2 ? phi[ID(i, j, k - 2)] : phi[cl], phi[cl], phi[cr]);
                else fv = tvd(k + 1 < NZ ? phi[ID(i, j, k + 1)] : phi[cr], phi[cr], phi[cl]);
                double flx = F * fv - D * (phi[cr] - phi[cl]);
                out[cl] -= flx; out[cr] += flx;
            }
        }
        /* update */
        double rel = 0, rem = 0;
        for (int c = 0; c < N; c++) {
            double iv = 1.0 / V[c];
            double da = (na[c] + a[c] * divF[c]) * iv, db = (nb[c] + b[c] * divF[c]) * iv;
            if (mode == 0) {
                double diss = b[c] / tau;                          /* mol/m3/s */
                double qv = diss * dH;                             /* W/m3 */
                double cool = (Aw[c] > 0) ? Uw * Aw[c] * (a[c] - Tj) * iv : 0;   /* W/m3 */
                double sfeed = (on && src[c] > 0) ? feed_rate / zv : 0;           /* mol/m3/s */
                a[c] += dt * (da + (qv - cool) / (rho * cpv));
                b[c] += dt * (db - diss + sfeed);
                if (b[c] < 0) b[c] = 0;
                rel += qv * V[c] * dt; rem += cool * V[c] * dt; fed += sfeed * V[c] * dt;
            } else {
                double cool = (Aw[c] > 0) ? Uw * Aw[c] * (T[c] - Tj) * iv : 0;
                double sm = (on && src[c] > 0) ? feed_rate / zv : 0;               /* kg/m3/s of acid solution */
                a[c] += dt * (da - cool + sm * cp_in * T_in);
                b[c] += dt * (db + sm);
                if (b[c] < 0) b[c] = 0;
                rem += cool * V[c] * dt;
            }
        }
        released += rel; removed += rem;
    }
    fclose(ts); fclose(sp);
    snprintf(fn, sizeof fn, "%s_end.bin", argv[2]); FILE *fe = fopen(fn, "wb"); fwrite(T, sizeof(double), N, fe); fwrite(b, sizeof(double), N, fe); fclose(fe);
    fprintf(stderr, "done: released %.6e J, removed %.6e J, fed %.6e\n", released, removed, fed);
    (void)kmol; (void)prt; (void)cpv;
    return 0;
}
