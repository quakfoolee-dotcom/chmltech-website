/* Virtual plant for the digital twin study: transient temperature and undissolved oxidant on a frozen, steady velocity
   field computed in the frame rotating with the anchor (OpenFOAM SRF face fluxes mapped to a structured r, theta, z
   grid), coupled to a well-mixed cooling jacket. Derived from the solver of the graphene oxide oxidation CFD paper
   (same discretization: finite volume, explicit Euler, van Leer TVD convection, central diffusion, divergence
   correction). Additions: (1) a jacket temperature state Tj with coolant flow and holdup, so that the jacket outlet
   temperature is a measurement and coolant loss is a fault; (2) restart from a saved state, so that a batch can be
   run in segments with a different flow field, heat or coolant in each; (3) lab-fixed probes, sampled at the rotating
   position theta_lab - Omega t; (4) lab-frame aggregates (mean and maximum per r, z cell and theta_lab sector).
   Feed: oxidant enters a zone fixed in the lab (it turns at -Omega in this frame) and dissolves first-order with
   time constant tau, releasing mult * dH per mol.
   Build: gcc -O3 -march=native -o plant plant.c -lm
   Usage: plant in.bin out_prefix */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

static int NR, NT, NZ, N;
#define ID(i,j,k) ((k)*NT*NR + (j)*NR + (i))
static double vl(double r) { return (r > 0) ? 2.0 * r / (1.0 + r) : 0.0; }
static inline double tvd(double cuu, double cu, double cd) {
    double den = cd - cu; if (fabs(den) < 1e-300) return cu;
    double r = (cu - cuu) / den; return cu + 0.5 * vl(r) * den;
}
static double *rd(FILE *f, long n) { double *a = malloc(n * sizeof(double)); if (fread(a, sizeof(double), n, f) != (size_t)n) { fprintf(stderr, "short read\n"); exit(2); } return a; }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: plant in.bin out_prefix\n"); return 1; }
    FILE *f = fopen(argv[1], "rb"); if (!f) return 1;
    int hdr[4]; if (fread(hdr, sizeof(int), 4, f) != 4) return 2;
    NR = hdr[0]; NT = hdr[1]; NZ = hdr[2]; int nprobe = hdr[3]; N = NR * NT * NZ;
    double *par = rd(f, 48);
    double dt = par[0], t0 = par[1], t1 = par[2], omega = par[3], rho = par[4], cpv = par[5];
    double Uw = par[6], T0 = par[7], dH = par[8], mult = par[9], tau = par[10], feed_rate = par[11];
    double th_feed = par[12], ts_dt = par[13], agg_dt = par[14];
    double zr = par[15], zr_w = par[16], zth_w = par[17], zz0 = par[18], zz1 = par[19];
    double Mjcp = par[20], mccp = par[21], Tin = par[22], Tj0 = par[23];
    int restart = (int)par[24], NS = (int)par[25];
    double *V = rd(f, N), *rc = rd(f, NR), *thc = rd(f, NT), *zc = rd(f, NZ);
    double *Fr = rd(f, (long)(NR + 1) * NT * NZ), *Ft = rd(f, (long)NR * NT * NZ), *Fz = rd(f, (long)NR * NT * (NZ + 1));
    double *Dr = rd(f, (long)(NR + 1) * NT * NZ), *Dt = rd(f, (long)NR * NT * NZ), *Dz = rd(f, (long)NR * NT * (NZ + 1));
    double *Aw = rd(f, N);
    double *pr = rd(f, nprobe), *pth = rd(f, nprobe), *pz = rd(f, nprobe);
    double *a = malloc(N * sizeof(double)), *b = malloc(N * sizeof(double));
    double Tj = Tj0;
    if (restart) { a = rd(f, N); b = rd(f, N); double x; if (fread(&x, sizeof(double), 1, f) != 1) return 2; Tj = x; }
    else for (int c = 0; c < N; c++) { a[c] = T0; b[c] = 0; }
    fclose(f);
    double *na = calloc(N, sizeof(double)), *nb = calloc(N, sizeof(double)), *src = calloc(N, sizeof(double));
    double Vtot = 0; for (int c = 0; c < N; c++) Vtot += V[c];
    double *divF = calloc(N, sizeof(double));
    for (int k = 0; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 0; i < NR; i++) {
        int c = ID(i, j, k);
        divF[c] = Fr[(k * NT + j) * (NR + 1) + i + 1] - Fr[(k * NT + j) * (NR + 1) + i]
                + Ft[c] - Ft[ID(i, (j - 1 + NT) % NT, k)] + Fz[((k + 1) * NT + j) * NR + i] - Fz[(k * NT + j) * NR + i];
    }
    /* probe cell indices in r and z (nearest) */
    int *pi = malloc(nprobe * sizeof(int)), *pk = malloc(nprobe * sizeof(int));
    for (int p = 0; p < nprobe; p++) {
        double bd = 1e9; for (int i = 0; i < NR; i++) if (fabs(rc[i] - pr[p]) < bd) { bd = fabs(rc[i] - pr[p]); pi[p] = i; }
        bd = 1e9; for (int k = 0; k < NZ; k++) if (fabs(zc[k] - pz[p]) < bd) { bd = fabs(zc[k] - pz[p]); pk[p] = k; }
    }
    char fn[512];
    snprintf(fn, sizeof fn, "%s_ts.bin", argv[2]); FILE *ts = fopen(fn, "wb");
    snprintf(fn, sizeof fn, "%s_agg.bin", argv[2]); FILE *ag = fopen(fn, "wb");
    int nrow = 12 + nprobe;
    double *row = malloc(nrow * sizeof(double));
    float *amean = malloc((size_t)NZ * NR * NS * sizeof(float)), *amax = malloc((size_t)NZ * NR * NS * sizeof(float));
    double *vsum = malloc((size_t)NZ * NR * NS * sizeof(double)), *tsum = malloc((size_t)NZ * NR * NS * sizeof(double));
    long nsteps = (long)llround((t1 - t0) / dt);
    double dtr = (t1 - t0) / nsteps;
    double released = 0, removed = 0, Qw = 0;
    long ts_every = (long)llround(ts_dt / dtr), ag_every = (long)llround(agg_dt / dtr);
    if (ts_every < 1) ts_every = 1; if (ag_every < 1) ag_every = 1;
    const double TWO_PI = 2 * M_PI;
    for (long it = 0; it <= nsteps; it++) {
        double t = t0 + it * dtr;
        /* wall heat flow to jacket (W) at the current state */
        Qw = 0; for (int c = 0; c < N; c++) if (Aw[c] > 0) Qw += Uw * Aw[c] * (a[c] - Tj);
        if (it % ts_every == 0) {
            double Tm = 0, Tmx = -1e9, sm = 0; int cm = 0;
            for (int c = 0; c < N; c++) { Tm += a[c] * V[c]; sm += b[c] * V[c]; if (a[c] > Tmx) { Tmx = a[c]; cm = c; } }
            int ci = cm % NR, cj = (cm / NR) % NT, ck = cm / (NR * NT);
            double thl = fmod(thc[cj] + omega * t, TWO_PI); if (thl < 0) thl += TWO_PI;
            row[0] = t; row[1] = Tm / Vtot; row[2] = Tmx; row[3] = rc[ci]; row[4] = thl; row[5] = zc[ck];
            row[6] = Tj; row[7] = Qw; row[8] = sm; row[9] = released; row[10] = removed; row[11] = Tin;
            for (int p = 0; p < nprobe; p++) {
                /* anchor-frame angle of the lab probe; linear interpolation in theta */
                double tha = fmod(pth[p] - omega * t, TWO_PI); if (tha < 0) tha += TWO_PI;
                double x = tha / (TWO_PI / NT) - 0.5; int j0 = (int)floor(x); double fr = x - j0;
                int ja = (j0 % NT + NT) % NT, jb = (ja + 1) % NT;
                row[12 + p] = (1 - fr) * a[ID(pi[p], ja, pk[p])] + fr * a[ID(pi[p], jb, pk[p])];
            }
            fwrite(row, sizeof(double), nrow, ts);
        }
        if (it % ag_every == 0) {
            int M = NZ * NR * NS;
            for (int q = 0; q < M; q++) { vsum[q] = 0; tsum[q] = 0; amax[q] = -1e9f; }
            for (int k = 0; k < NZ; k++) for (int j = 0; j < NT; j++) {
                double thl = fmod(thc[j] + omega * t, TWO_PI); if (thl < 0) thl += TWO_PI;
                int s = (int)(thl / (TWO_PI / NS)); if (s >= NS) s = NS - 1;
                for (int i = 0; i < NR; i++) {
                    int c = ID(i, j, k), q = (k * NR + i) * NS + s;
                    vsum[q] += V[c]; tsum[q] += a[c] * V[c]; if (a[c] > amax[q]) amax[q] = (float)a[c];
                }
            }
            for (int q = 0; q < M; q++) amean[q] = vsum[q] > 0 ? (float)(tsum[q] / vsum[q]) : NAN;
            fwrite(&t, sizeof(double), 1, ag); fwrite(amean, sizeof(float), M, ag); fwrite(amax, sizeof(float), M, ag);
        }
        if (it == nsteps) break;
        int on = feed_rate > 0;
        double thz = th_feed - omega * t, zv = 0;
        if (on) {
            for (int k = 0; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 0; i < NR; i++) {
                int c = ID(i, j, k); src[c] = 0;
                if (zc[k] < zz0 || zc[k] > zz1 || fabs(rc[i] - zr) > zr_w) continue;
                double d = fmod(thc[j] - thz, TWO_PI); if (d > M_PI) d -= TWO_PI; if (d < -M_PI) d += TWO_PI;
                if (fabs(d) <= zth_w) { src[c] = 1; zv += V[c]; }
            }
        }
        for (int q = 0; q < 2; q++) {
            double *phi = q ? b : a, *out = q ? nb : na;
            for (int c = 0; c < N; c++) out[c] = 0;
            for (int k = 0; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 1; i < NR; i++) {
                double F = Fr[(k * NT + j) * (NR + 1) + i], D = Dr[(k * NT + j) * (NR + 1) + i];
                int cl = ID(i - 1, j, k), cr = ID(i, j, k); double fv;
                if (F >= 0) fv = tvd(i >= 2 ? phi[ID(i - 2, j, k)] : phi[cl], phi[cl], phi[cr]);
                else fv = tvd(i + 1 < NR ? phi[ID(i + 1, j, k)] : phi[cr], phi[cr], phi[cl]);
                double flx = F * fv - D * (phi[cr] - phi[cl]); out[cl] -= flx; out[cr] += flx;
            }
            for (int k = 0; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 0; i < NR; i++) {
                int c = ID(i, j, k); double F = Ft[c], D = Dt[c];
                if (F == 0 && D == 0) continue;
                int jp = (j + 1) % NT, jm = (j - 1 + NT) % NT, jpp = (j + 2) % NT;
                int cl = c, cr = ID(i, jp, k); double fv;
                if (F >= 0) fv = tvd(phi[ID(i, jm, k)], phi[cl], phi[cr]);
                else fv = tvd(phi[ID(i, jpp, k)], phi[cr], phi[cl]);
                double flx = F * fv - D * (phi[cr] - phi[cl]); out[cl] -= flx; out[cr] += flx;
            }
            for (int k = 1; k < NZ; k++) for (int j = 0; j < NT; j++) for (int i = 0; i < NR; i++) {
                double F = Fz[(k * NT + j) * NR + i], D = Dz[(k * NT + j) * NR + i];
                int cl = ID(i, j, k - 1), cr = ID(i, j, k); double fv;
                if (F >= 0) fv = tvd(k >= 2 ? phi[ID(i, j, k - 2)] : phi[cl], phi[cl], phi[cr]);
                else fv = tvd(k + 1 < NZ ? phi[ID(i, j, k + 1)] : phi[cr], phi[cr], phi[cl]);
                double flx = F * fv - D * (phi[cr] - phi[cl]); out[cl] -= flx; out[cr] += flx;
            }
        }
        double rel = 0, rem = 0;
        for (int c = 0; c < N; c++) {
            double iv = 1.0 / V[c];
            double da = (na[c] + a[c] * divF[c]) * iv, db = (nb[c] + b[c] * divF[c]) * iv;
            double diss = b[c] / tau, qv = diss * dH * mult;
            double cool = (Aw[c] > 0) ? Uw * Aw[c] * (a[c] - Tj) * iv : 0;
            double sfeed = (on && src[c] > 0) ? feed_rate / zv : 0;
            a[c] += dtr * (da + (qv - cool) / (rho * cpv));
            b[c] += dtr * (db - diss + sfeed); if (b[c] < 0) b[c] = 0;
            rel += qv * V[c] * dtr; rem += cool * V[c] * dtr;
        }
        /* jacket: Mj cp dTj/dt = Qw + mc cp (Tin - Tj) */
        Tj += dtr * (Qw + mccp * (Tin - Tj)) / Mjcp;
        released += rel; removed += rem;
    }
    fclose(ts); fclose(ag);
    snprintf(fn, sizeof fn, "%s_end.bin", argv[2]); FILE *fe = fopen(fn, "wb");
    fwrite(a, sizeof(double), N, fe); fwrite(b, sizeof(double), N, fe); fwrite(&Tj, sizeof(double), 1, fe);
    double tend = t1; fwrite(&tend, sizeof(double), 1, fe); fclose(fe);
    fprintf(stderr, "done: released %.6e J, removed %.6e J, Tj %.4f\n", released, removed, Tj);
    return 0;
}
