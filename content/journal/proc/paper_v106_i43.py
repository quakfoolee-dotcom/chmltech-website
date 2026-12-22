"""Chmltech Online Journal, Vol. 106, Issue 43: Visual Inspection with Few Defects
(Draft V3, Dec 16 2026). Paper A3 of the series "AI for smart manufacturing".

Three ways to automate visual inspection compared on cost on Amazon's VisA images (four products): a golden-image
comparison, patch-memory anomaly detection trained on good parts only, and a supervised classifier trained on a few defect
images. The question for a small plant: how many good parts, and how many defect pictures, before automated inspection pays?
Model: models/visinspect/ (visinspect_V3.py, results_V3.json); figures: figure-scripts/visinspect_figs.py (V2).

Changelog
  V1 (Dec 14 2026): first draft (model V2).
  V2 (Dec 15 2026): after the red team (model V3).
    - Facts corrected: nine capsule defects cut by the crop (eight more mostly); defect kinds cashew 8, macaroni 6; shift is
      about 2 pixels after reduction; threshold described as the 99th percentile of 60 images (about 2-3% false rejects).
    - Memory bank raised to 40,000 patches; nested one-class draws (4); supervised draws 10; standard deviations in tables
      and figure bands; claims worded against draw-to-draw noise (capsules ties, "five defects" on three products).
    - New Section 5.4 and Table 5: leave-one-defect-kind-out test; "learns only kinds it has seen" replaced by measured result.
    - Drift test adds the supervised classifier and averages three draws; counts of set-ups above no inspection computed.
    - Human comparison now counts inspectors' false rejects (See 2015: 85% hits, 35% false rejects).
    - Minor: glosses (one-class, features, logistic regression, AUROC scale), settings stated, notation d for defect images,
      Figure 1 colour scaling and cashew wording, Figure 2 per product, Figure 3 shared legend, limitations on budgets and
      the cost-blind threshold, "hardest case" wording, min/max computed.
  V3 (Dec 16 2026): after the reference check.
    - PatchCore-on-VisA limitation rewritten against Zou et al.'s 92.4% average image AUROC (Roth dropped there).
    - Introduction: Roth's MVTec AD result stated as ranking (image AUROC up to 99.6%), not defects caught; See (2015)
      stated with 82 inspectors, 85% hits and 35% false rejects; softer wording for See (2012) and Czimmermann.
    - VisA repository added as a data reference for the licence and the official split.
    - Entries: Zou DOI and editors; Zagoruyko pages, editors and DOI; Bergmann DOI link and dash; Pedregosa issue removed.
    - Table 1 note says the good training images include the 60 threshold images; "few weeks of rejects" stated as an
      assumption; pretrained weights credited to torchvision.
  Published Dec 21 2026 (site V5.163); issue number confirmed.
"""
import json, os
import numpy as np
_H = os.path.dirname(os.path.abspath(__file__))
_M = os.path.join(_H, "models", "visinspect")
_RJ = json.load(open(os.path.join(_M, "results_V3.json"), encoding="utf-8"))
_R = _RJ["results"]; _CL = _RJ["classes"]

SLUG = "visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost"
PUBLISHED = "2026-12-21"
META = dict(
    volume=106, issue=43,
    title='Visual Inspection with Few Defects: Golden Images, Anomaly Detection and Supervised Classifiers Compared on Cost',
    short_title='Visual Inspection with Few Defects',
    meta='How many good parts and how many defect pictures does automated visual inspection need before it pays? Three methods compared on cost on the VisA images.',
    keywords=['visual inspection', 'anomaly detection', 'machine vision', 'quality control', 'PatchCore', 'VisA',
              'small and medium-sized enterprises', 'cost of quality'],
)
DIVISION = "Division of Artificial Intelligence and Machine Learning"

REFS = {
    'a1': ('Lee, Q. F. (2026). The smart manufacturing AI stack for SMEs: A reference architecture and value map. <em>Chmltech Online Journal</em>, 106(41).',
           'https://www.chmltech.com/post/the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map'),
    'a2': ('Lee, Q. F. (2026). Predictive maintenance when failures are rare: Condition alarms, remaining-life models and fixed intervals compared on cost. <em>Chmltech Online Journal</em>, 106(42).',
           'https://www.chmltech.com/post/predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost'),
    'see2012': ('See, J. E. (2012). <em>Visual inspection: A review of the literature</em> (Report No. SAND2012-8590). Sandia National Laboratories.',
                'https://www.sandia.gov/research/publications/details/visual-inspection-a-review-of-the-literature-2012-10-01/'),
    'see2015': ('See, J. E. (2015). Visual inspection reliability for precision manufactured parts. <em>Human Factors, 57</em>(8), 1427–1442.',
                'https://doi.org/10.1177/0018720815602389'),
    'visa': ('Amazon Science. (2022). <em>SPot-the-difference (SPD) and the Visual Anomaly (VisA) dataset</em> [Data set and code]. GitHub.',
             'https://github.com/amazon-science/spot-diff'),
    'czimmermann': ('Czimmermann, T., Ciuti, G., Milazzo, M., Chiurazzi, M., Roccella, S., Oddo, C. M., &amp; Dario, P. (2020). Visual-based defect detection and classification approaches for industrial applications—A survey. <em>Sensors, 20</em>(5), 1459.',
                    'https://doi.org/10.3390/s20051459'),
    'liu': ('Liu, J., Xie, G., Wang, J., Li, S., Wang, C., Zheng, F., &amp; Jin, Y. (2024). Deep industrial image anomaly detection: A survey. <em>Machine Intelligence Research, 21</em>(1), 104–135.',
            'https://doi.org/10.1007/s11633-023-1459-z'),
    'bergmann': ('Bergmann, P., Fauser, M., Sattlegger, D., &amp; Steger, C. (2019). MVTec AD—A comprehensive real-world dataset for unsupervised anomaly detection. In <em>Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</em> (pp. 9584–9592).',
                 'https://doi.org/10.1109/CVPR.2019.00982'),
    'zou': ('Zou, Y., Jeong, J., Pemula, L., Zhang, D., &amp; Dabeer, O. (2022). SPot-the-difference self-supervised pre-training for anomaly detection and segmentation. In S. Avidan, G. Brostow, M. Cissé, G. M. Farinella, &amp; T. Hassner (Eds.), <em>Computer Vision – ECCV 2022</em> (Lecture Notes in Computer Science, Vol. 13690, pp. 392–408). Springer.',
            'https://doi.org/10.1007/978-3-031-20056-4_23'),
    'roth': ('Roth, K., Pemula, L., Zepeda, J., Schölkopf, B., Brox, T., &amp; Gehler, P. (2022). Towards total recall in industrial anomaly detection. In <em>Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)</em> (pp. 14298–14308).',
             'https://doi.org/10.1109/CVPR52688.2022.01392'),
    'zagoruyko': ('Zagoruyko, S., &amp; Komodakis, N. (2016). Wide residual networks. In R. C. Wilson, E. R. Hancock, &amp; W. A. P. Smith (Eds.), <em>Proceedings of the British Machine Vision Conference (BMVC)</em> (pp. 87.1–87.12). BMVA Press.',
                  'https://doi.org/10.5244/C.30.87'),
    'deng': ('Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., &amp; Fei-Fei, L. (2009). ImageNet: A large-scale hierarchical image database. In <em>2009 IEEE Conference on Computer Vision and Pattern Recognition</em> (pp. 248–255). IEEE.',
             'https://doi.org/10.1109/CVPR.2009.5206848'),
    'fawcett': ('Fawcett, T. (2006). An introduction to ROC analysis. <em>Pattern Recognition Letters, 27</em>(8), 861–874.',
                'https://doi.org/10.1016/j.patrec.2005.10.010'),
    'pedregosa': ('Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., &amp; Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. <em>Journal of Machine Learning Research, 12</em>, 2825–2830.',
                  'https://jmlr.org/papers/v12/pedregosa11a.html'),
}

DOWNLOADS = [
    dict(file='visual_inspection_methods.py', label='Inspection comparison model', note='visinspect_V3.py: the three methods, the threshold rule, cost scoring and all experiments (Python 3 with numpy, pillow, scikit-learn, torch, torchvision). Needs the VisA images'),
    dict(file='chmltech-visual-inspection-model.zip', label='Model package', note='Model, results, README with where to get the VisA images (CC BY 4.0) and the official split file'),
]
DOWNLOADS_BOX = dict(title="Download the visual inspection model", button="Model and results",
                     note="Free, no sign-up. Rerun the comparison, change the cost of an escaped defect or the defect rate, or point it at your own images.")

BODY = r"""
## Introduction

Most small plants inspect their products by eye. An operator looks at each part, or a sample of parts, and rejects the ones that look wrong. People are good at this in short bursts and unreliable over a shift. A review for Sandia National Laboratories found inspection performance shaped by the task, the environment, the inspector and the organization, and imperfect even under good conditions [@see2012]. A later experiment with 82 inspectors of precision parts found that they caught 85% of defects, close to an industry average of about 80%, while also rejecting 35% of good parts [@see2015]. Automated inspection with cameras has been used for decades, first with hand-crafted image-processing methods and now increasingly with learned models [@czimmermann].

The learned models split into two families. Supervised classifiers learn what a defect looks like from labelled examples of good and bad parts. Anomaly detectors learn only what a good part looks like and flag anything that differs [@liu]. For a small plant the difference matters, because defects are rare by design. A line making one defect in a hundred parts produces thousands of good images for every few dozen defects, and new kinds of defect keep appearing. Public benchmarks such as MVTec AD [@bergmann] and VisA [@zou] were built for anomaly detection for this reason, and a method that compares image patches with a memory of good patches, using good images only, ranks defective images above good ones almost perfectly on MVTec AD (image-level AUROC up to 99.6%) [@roth].

The first paper of this series scored visual inspection as a strong first AI project for two of its three example firms, because they already had cameras or could add one cheaply [@a1]. The second paper asked how many recorded failures predictive maintenance needs before it beats a fixed interval [@a2]. This paper asks the same question of inspection: how many good images, and how many pictures of defects, does automated inspection need before it pays? It compares three methods on four products from the VisA data set, scores them on the cost of escaped defects and false rejects rather than on a ranking measure alone, and tests what happens when the lighting or the part position at the station changes and when a kind of defect appears that a classifier has not seen.

## Data

VisA (Visual Anomaly) is a public set of 10,821 high-resolution images of twelve products, 9,621 of them good and 1,200 defective, with pixel masks marking each defect and a label naming its kind [@zou]. It is released under a Creative Commons Attribution 4.0 licence, with an official split into training images (good only) and test images (good and defective) [@visa]. Four products were used here, chosen to cover the three kinds of scene in the set (Table 1): a printed circuit board (PCB1), a tray of several capsules in varying positions and poses, a single cashew nut, and a tray of four aligned macaroni pieces.

TABLE The four VisA products used, with the official split. || Defect kinds: number of distinct defect labels in VisA's annotation file; an image can carry more than one. Every test defect was used; the training images are all good and include the 60 set aside to set thresholds.
| Product | Scene | Defect kinds | Good training images | Good test images | Defective test images |
{T1}

All images were resized so that the short side was 256 pixels and centre-cropped to 224 by 224, the input size of the pretrained network used below. That is a large reduction from the original images of about 1,500 by 1,000 pixels, and the crop cuts off the edges of the wider capsule images: nine of the 100 capsule defects lie entirely outside the crop and eight more lie mostly outside it. Both choices apply to every method alike and are discussed in Section 6.

## Methods

Table 2 summarizes the three methods. All produce a score for each part; a part is rejected when its score passes a threshold. Two of them learn from good parts only (one-class methods).

TABLE The three inspection methods, what each needs and how it scores a part. || All three use the same threshold rule: the 99th percentile of the scores of a separate set of 60 good images (a 1% target false-reject rate).
| Method | Needs | Score of a part |
| Golden image | Good images, aligned parts | How far its pixels stray from the average good image, in units of their normal spread |
| Patch memory | Good images | How far its most unusual small patch is from the nearest patch in a memory of good parts |
| Supervised classifier | Good images and some defect images | Probability of a defect from a classifier trained on both |

**Golden image.** The classical machine-vision approach compares each part with a reference. Here the reference is the pixel-by-pixel mean μ<sub>p</sub> and standard deviation σ<sub>p</sub> of the good training images, in grey scale after a light blur (radius 2 pixels), and a part's score is the 99th percentile over its pixels of

TEX z_p = \frac{|x_p - \mu_p|}{\sigma_p + \epsilon}

Eq. (1) is the number of standard deviations, the normal spread, by which pixel p of the part departs from the good average; ε = 0.02 keeps flat regions from dominating. A high percentile rather than the maximum makes the score less sensitive to a single noisy pixel. The method needs no learning beyond averaging, but it assumes every part sits in the same place under the same light.

**Patch memory.** Following PatchCore [@roth], each image is passed through a Wide ResNet-50 network [@zagoruyko] pretrained on ImageNet's everyday photographs [@deng] (the weights distributed with the torchvision library), not on any industrial images. The network turns each of 784 small patches of the image into a list of numbers (features) describing it, taken from two intermediate layers and averaged over each 3-by-3 neighbourhood. The patches of the good training images form a memory bank 𝓜. A part's score is the distance from its most unusual patch to the nearest good patch:

TEX s(x) = \max_{i} \min_{m \in \mathcal{M}} \lVert f_i(x) - m \rVert

where f<sub>i</sub>(x) describes patch i of part x. Eq. (2) asks, for every patch of the part, whether anything like it was seen on a good part, and scores the part by its worst patch. The same distances, mapped back onto the image, give a heat map of where the part looks unusual. Two simplifications kept the method within a two-core computer: each patch's 1,536 numbers were compressed to 256 by a fixed random projection, and the memory bank was capped at 40,000 patches (about 51 images' worth) by random sampling, where PatchCore selects a representative subset more carefully.

**Supervised classifier.** A logistic regression [@pedregosa], a simple statistical model that weighs the features into a defect probability, was trained on features of the same network averaged and maxed over the whole image (2,048 numbers, with a moderate penalty on large weights, C = 0.1). It used all good training images except the 60 threshold images and d defect images, with the few defect images weighted as heavily as the many good ones. With few defects, a simple linear model on fixed features is the realistic choice; training a whole network on so few examples would be expected to overfit.

**Threshold and cost.** For all three methods, 60 good training images were set aside and not used to build the reference, the memory bank or the classifier. The threshold is the 99th percentile of their scores, which falls between the highest and second-highest of the 60; in practice it rejects about 2 to 3% of new good parts rather than the 1% aimed at. A plant can always set a threshold this way, because good parts are plentiful; it cannot set one against defects it has not seen. Each method is then scored on the test images by its false-reject rate (good parts rejected) and its miss rate (defective parts passed), combined into a cost per 1,000 parts,

TEX \text{cost} = 1000 \times \left[(1 - \pi)\,\text{FRR} \cdot c_r + \pi \cdot \text{miss} \cdot c_e\right]

where π is the defect rate, c<sub>r</sub> the cost of rejecting a good part and c<sub>e</sub> the cost of a defect escaping to the customer. Eq. (3) uses π = 1%, c<sub>r</sub> = 1 and c<sub>e</sub> = {ESC}: an escape, with its returns, rework, complaint handling and lost goodwill, costs fifty times the scrapped or re-checked good part. With no inspection at all, every defect escapes and the cost is {NOINSP} per 1,000 parts. Because the threshold is set on good parts only, it does not depend on these costs, and the cost of any other defect rate or escape cost can be recomputed exactly from the false-reject and miss rates in the downloadable results. The area under the ROC curve (AUROC), the probability that a randomly chosen defective part scores above a randomly chosen good one [@fawcett], is reported alongside as a threshold-free measure: 1.0 is perfect ranking and 0.5 a coin toss.

## Evaluation Design

**How many good images.** The golden image and the patch memory were set up from k good training images, for k from 5 to 200. Each of four draws fixed its 60 threshold images and then used growing subsets of the remaining good images, so that the curves for different k are paired. All test images were scored.

**How many defect images.** The supervised classifier was trained with d defect images, for d from 5 to 50, drawn ten times at random from the test defects, and scored on the remaining test defects and all good test images. Because the defects were drawn at random, the training defects usually include examples of each kind that appears in testing, which favours the classifier.

**New kinds of defect.** To test that advantage, each defect kind with at least six images was held out in turn: half of its images were scored, and the classifier was trained on 20 defect images either excluding that kind ("unseen") or drawn from all the rest including the other half of it ("seen"), five times each. The patch memory with 200 good images was scored on the same held-out images.

**Station drift.** Lighting and fixturing change at real inspection stations. The test images were altered in two ways: 20% brighter, and shifted by 8 pixels in each direction in the original image (about 2 pixels after reduction) and rotated by 3 degrees. All three methods, with their references, classifier (20 defect images) and thresholds set on unaltered images, scored them, over three draws.

## Results

### 5.1 What the patch memory sees

FIG fig1-example-parts || A good and a defective test part for each product, with the patch-memory heat map of the defective part and the defect marked in the data set (outline). The defective part shown is the test defect with the largest marked area. The heat-map colour is scaled separately for each product, so brightness cannot be compared between rows. || A grid of four rows and three columns. Rows: circuit board, capsules, cashew and macaroni. Columns: a good part, a defective part, and the defective part in grey with a heat map overlaid and the marked defect outlined in cyan. On the circuit board the heat map lights up both ultrasonic sensors, which are the marked defect. On the capsules it lights the one marked capsule. On the cashew it covers two nuts stuck together, brightest where the second nut joins. On the macaroni it marks a small defect at the edge of one piece. ||

Figure 1 shows how the patch memory localizes defects without ever having seen one. On each product the brightest region of the heat map coincides with the defect marked in the data set: the two sensors of the circuit board, one capsule among many, the joined nuts, and a small spot at the edge of one piece of macaroni. That localization is useful in its own right, because an operator can check a rejected part at the marked spot rather than over its whole surface. These examples are the most visible defects in each set; small surface defects produce fainter maps.

### 5.2 How many good images are needed

TABLE Results of the one-class methods set up from {KMAX} good images, and of the patch memory from 5. || Mean of four draws; ± one standard deviation across draws. Cost per 1,000 parts at a 1% defect rate and an escape cost of {ESC}; no inspection costs {NOINSP}. FRR: false-reject rate measured on the good test images (target 1%). Miss: share of defects passed.
| Product | Golden image AUROC | Golden image cost | Patch memory AUROC | Patch memory cost | Patch memory FRR | Patch memory miss | Patch memory cost, 5 good images |
{T3}

FIG fig2-good-images-needed || Area under the ROC curve (top) and cost per 1,000 parts (bottom) of the patch memory (solid) and the golden image (dashed) as the number of good images used to set them up grows from 5 to 200, one column per product. Bands span ± one standard deviation across four draws. || Eight small line charts with a logarithmic x-axis of good images from 5 to 200. Top row, AUROC: the patch memory reaches {AUC_P_cashew} on the cashew, {AUC_P_pcb1} on the circuit board and {AUC_P_macaroni1} on the macaroni, and stays near {AUC_P_capsules} on the capsules, where the golden image is about equal; elsewhere the golden image is lower. Bottom row, cost against a no-inspection line at {NOINSP}: the patch memory falls to {C_P_cashew} on the cashew, {C_P_pcb1} on the circuit board, {C_P_macaroni1} on the macaroni and {C_P_capsules} on the capsules, while the golden image stays between about {GOLDALLLO} and {GOLDALLHI}, close to no inspection. ||

With {KMAX} good images the patch memory cost less than the golden image on every product, and ranked defects better on three (Table 3, Figure 2): on the circuit board it cost {C_P_pcb1} per 1,000 parts against {C_G_pcb1}, and on the cashew {C_P_cashew} against {C_G_cashew}. On the capsules both ranked defects barely better than chance (AUROC about 0.6). The golden image improved little on no inspection, and on the macaroni hardly at all, because the parts are not aligned (the circuit boards, for example, appear turned end to end) and the lighting varies a little from image to image, so that good parts already differ from the average by more than many defects do.

The number of good images mattered less than the product. On the cashew, a single aligned object, the patch memory was close to its best from the first five good images ({C_P5_cashew} per 1,000 parts against {C_P_cashew} with {KMAX}). On the circuit board its AUROC rose from {AUC_P5_pcb1} with five images to {AUC_P_pcb1} with {KMAX}, and its cost fell from {C_P5_pcb1} to {C_P_pcb1}; on the macaroni the cost fell from {C_P5_macaroni1} to {C_P_macaroni1}. Most of the gain came by 50 to 100 images, but the memory bank holds only about 51 images' worth of patches, so a larger bank could gain more. On the capsules, several loose objects in varying poses, the method stayed weak: a memory of good patches does not know that a capsule lying at an unusual angle is acceptable, and some capsule defects fell outside the crop.

Even at its best, the patch memory missed many defects at the strict threshold: {MISS_P_cashew}% on the cashew, {MISS_P_pcb1}% on the circuit board and more on the other two. A high AUROC does not mean a low miss rate at a strict threshold, because the ranking can be good overall while the hardest defects still score below the most unusual good parts. The realized false-reject rates on the test images, between {FRRLO}% and {FRRHI}%, are above the 1% target because a 99th percentile of 60 images sits between the two highest of them; with only 50 to 100 good test images per product, one rejected part moves the rate by one or two points.

### 5.3 What a few defect images add

TABLE Results of the supervised classifier by the number of defect images used in training. || Mean ± one standard deviation over ten draws. Cost per 1,000 parts as in Table 3, scored on the test defects not used for training; the threshold is set on held-out good images in the same way. For comparison, the last column repeats the patch memory's cost with {KMAX} good images.
| Product | 5 defects | 10 defects | 20 defects | 50 defects | AUROC with 20 defects | Patch memory, {KMAX} good |
{T4}

FIG fig3-defect-images || Cost per 1,000 parts of the supervised classifier as the number of defect images in training grows from 5 to 50 (solid, with a band of ± one standard deviation across ten draws), against the patch memory and the golden image set up from {KMAX} good images and no inspection. || Four small line charts, one per product, with a logarithmic x-axis of defect images from 5 to 50. The supervised classifier's cost falls on the circuit board from {C_S5_pcb1} to {C_S50_pcb1}, on the cashew from {C_S5_cashew} to {C_S50_cashew} and on the macaroni from {C_S5_macaroni1} to {C_S50_macaroni1}, below the patch memory from the first five defects; on the capsules it falls from {C_S5_capsules} to {C_S50_capsules}, from about the patch memory's level to somewhat below it. On the macaroni the golden-image line lies almost on the no-inspection line. ||

A few pictures of defects changed the picture (Table 4, Figure 3). With only five defect images, the supervised classifier cost clearly less than the patch memory with {KMAX} good images on {WIN5LIST}, and about the same on the capsules. With twenty it cost {C_S20_pcb1} on the circuit board, {C_S20_cashew} on the cashew and {C_S20_macaroni1} on the macaroni, between a quarter and a half of the patch memory's cost, with AUROC of {AUCS20MIN} or higher. The capsules were again the hard case: the classifier ranked defects much better than the patch memory (AUROC {AUC_S20_capsules} with twenty defects against {AUC_P_capsules}), but its cost fell only to {C_S50_capsules} with fifty. Differences smaller than the standard deviations in Table 4 should not be read as real.

How the threshold is set matters as much as the classifier. Trained with the few defect images weighted heavily, the classifier's own 0.5 probability cut rejected almost no good parts and passed most defects when it had seen few of them: with five defect images it cost {HALF5_pcb1} on the circuit board at the 0.5 cut, against {C_S5_pcb1} with the threshold set on held-out good parts.

### 5.4 Defects the classifier has not seen

TABLE Miss rates on held-out images of each defect kind for the classifier trained on 20 defects that exclude the kind (unseen) or include it (seen), and for the patch memory with {KMAX} good images. || Mean over the defect kinds with at least six images (number of kinds in brackets) and five draws; miss rate at the shared threshold rule. The capsules' most common kind, present in nearly every defective image, could not be held out.
| Product | Classifier, kind unseen | Classifier, kind seen | Patch memory |
{T5}

The classifier's advantage held up, on three products, for kinds it had not seen (Table 5). Trained without a kind, it missed {US_pcb1}% of that kind on the circuit board against {S_pcb1}% when the kind was included, and still fewer than the patch memory's {PM_pcb1}%; on the cashew it missed almost none either way, while the patch memory missed {PM_cashew}%. The capsules reversed the picture: there the classifier missed {US_capsules}% of an unseen kind, more than the patch memory's {PM_capsules}%. So a classifier is weaker on defect kinds absent from its training pictures, sometimes much weaker, and the patch memory, which needs no defects at all, remains a useful second opinion. VisA's kinds of defect on one product resemble each other more than a truly novel defect at a real station may resemble past rejects.

### 5.5 When the station changes

FIG fig4-station-drift || Cost per 1,000 parts of the patch memory, the golden image and the supervised classifier (20 defect images) on the test images as captured, with the lighting 20% brighter, and with the part shifted by about 2 pixels and rotated by 3 degrees; references, classifier and thresholds were set on unaltered images. Mean of three draws. || Three grouped bar charts, one bar group per product. Brighter lighting raised the patch memory's cost on the cashew from {D_P_none_cashew} to {D_P_bright_cashew}, the golden image's on the circuit board from {D_G_none_pcb1} to {D_G_bright_pcb1} and on the capsules from {D_G_none_capsules} to {D_G_bright_capsules}, and the supervised classifier's on the macaroni from {D_S_none_macaroni1} to {D_S_bright_macaroni1}. Shifting and rotating the part raised costs by less. ||

Changes at the station could undo the gains (Figure 4). With the lighting 20% brighter, the patch memory's cost on the cashew rose from {D_P_none_cashew} to {D_P_bright_cashew}, because the brighter images no longer matched the memory of good patches and it rejected {DFRR_cashew}% of good nuts. The supervised classifier was no more robust: on the macaroni its cost rose from {D_S_none_macaroni1} to {D_S_bright_macaroni1}, rejecting {DSFRR_macaroni1}% of good pieces, and on the circuit board it roughly doubled. The golden image, already poor, was pushed above no inspection on the circuit board and the capsules. In all, {NABOVE} of the twelve product–method set-ups cost more than no inspection under the brighter light, and {NDOUBLE} more than doubled their cost. A shift of about 2 pixels and a 3-degree rotation raised costs less, by up to {SHIFTMAX}% for the patch memory and the classifier. Some set-ups cost slightly less after a change, which reflects where the changed scores fell against the fixed threshold, not an improvement. A threshold set under one set of conditions cannot be trusted under another.

## Discussion

### 6.1 What it means for a small plant

CALLOUT Fix the lighting and fixturing first. Start with good images and a patch memory, which needs no defects and shows where a part looks wrong. Photograph every reject with the reason. Once ten to twenty pictures of real defects are on file, a simple classifier on the same features is likely to cut the cost of inspection sharply. Re-check thresholds on fresh good parts after any change to lighting, camera or fixture.

The results suggest a staged approach that mirrors the one for predictive maintenance in the previous paper [@a2], with one difference: in inspection, the data that is scarce (defects) is cheap to collect once a camera is in place, because every reject can be photographed. A patch memory can be set up from a few dozen good images on the day the camera is installed. It needs no defects, it marks where a part looks unusual, and on an aligned single object it was useful from the first five images. Its weakness is the strict threshold: at a 1% target false-reject rate it still missed a large share of defects.

A rough comparison with human inspection is possible but sensitive to assumptions. In the Sandia experiment, inspectors found 85% of defects but also rejected 35% of good parts [@see2015]. On Eq. (3), an inspector finding 80% of defects would cost about {HUMAN} per 1,000 parts from escapes alone, and about {HUMANFULL} counting a 35% false-reject rate as well. The patch memory ({PMLO} to {PMHI}) sits between these, and the supervised classifier with twenty defects ({S20LO} to {S20HI} on three products) is below both. Where an inspector's own false-reject rate is low, the patch memory is best used to flag parts and point at the suspect area for the inspector rather than to replace them; where inspectors reject many good parts to be safe, even the patch memory may cost less.

The fastest gain came from a few labelled defects. Five defect pictures already lowered the cost below the patch memory's on three products, and twenty, a few weeks of rejects on a line that rejects a part or two a day, were enough for a supervised classifier on pretrained features to cut it by more than half on those three. Collecting them costs little: a photograph of each reject, filed with its reason, at the same station and under the same light. The classifier is weaker on kinds of defect it has not seen, so the patch memory remains a useful second opinion alongside it.

Two cautions follow from the hardest cases. Loose objects in varying poses were the hardest case for every method; a plant facing such a product should first fix the presentation, with a fixture, a tray or a single object in view, before it chooses a model. And every method, the classifier included, could be thrown off by a change in lighting that a person would hardly notice, so the station's lighting and fixturing matter as much as the model.

### 6.2 Limitations

- **Low resolution and a centre crop.** Images were reduced to 224 by 224 pixels from about 1,500 by 1,000, which hides small defects, and the crop removed nine capsule defects entirely. Zou et al. report an image-level AUROC of 92.4% for the full PatchCore method averaged over all twelve VisA products [@zou]; here the simplified version reached {AUCRANGE3} on three of the four products and {AUC_P_capsules} on the capsules. The comparison between methods is fair, since all saw the same images, but the absolute costs are pessimistic.
- **Simplified patch memory.** A random projection of features and a randomly sampled memory bank of 40,000 patches stand in for PatchCore's selection of a representative subset; in a check during this study, raising the bank from 10,000 to 40,000 patches lowered the cost by up to 90 per 1,000 parts, and a larger bank may lower it further.
- **Defect images drawn from the test set.** The classifier's training defects came from the same pool as the defects it was scored on. The leave-one-kind-out test (Section 5.4) shows the effect of an unseen kind within VisA, but a truly novel defect at a real station may differ more.
- **Unequal good-image budgets.** The classifier used all good training images except the threshold images (390 to 844), more than the 200 given to the one-class methods; in a check, limiting it to 200 raised its cost by 10 to 35 per 1,000 and did not change the ranking.
- **Noisy thresholds.** A threshold set from 60 good images rests on the one or two most unusual of them, and the realized false-reject rate varied from draw to draw. A plant should set its threshold on several hundred good parts.
- **One cost model and a cautious threshold.** The escape cost of fifty times a false reject and the 1% defect rate are illustrative. The 1% false-reject target ignores that cost ratio; a looser threshold, accepting more false rejects for fewer escapes, lowered the patch memory's cost on the cashew and macaroni in a check. The downloadable results hold the false-reject and miss rates from which any other cost can be computed.
- **Four products, simulated drift.** The station changes were applied to images after capture; real changes in light, focus and fixturing are more varied.

### 6.3 A practical sequence

- Fix the presentation first: consistent lighting, a fixture or tray, one camera position. It helps every method and decides whether the golden image is usable at all.
- Collect a few hundred images of good parts and set up a patch memory; set its threshold on good parts it has not seen, and run it alongside the inspector, who checks the parts it flags.
- Photograph every reject at the station with the defect kind recorded.
- Once ten to twenty defects of the common kinds are on file, train a simple classifier on the same features, set its threshold on good parts, and compare its cost with the patch memory's on parts the inspector has judged; keep the patch memory as a second opinion for new kinds of defect.
- After any change to lighting, camera, lens or fixture, re-check the false-reject rate on fresh good parts before trusting the thresholds.

## Conclusions

This paper compared three ways to automate visual inspection on cost, on four products of the VisA data set, and asked how many good images and how many defect pictures each needs.

- A patch memory built from good images only cost less than a golden-image comparison on every product, and localized defects without having seen one. On a single aligned object it was close to its best from five good images; on the circuit board and macaroni it improved at least up to 50 to 100 good images.
- At a strict 1% target false-reject rate the patch memory still missed {MISSLO}% to {MISSHI}% of defects, so on these products it is better used to assist a careful inspector than to replace one.
- Twenty pictures of defects let a simple supervised classifier on the same pretrained features cut the cost by more than half on three of the four products, provided its threshold was set on good parts. It was weaker on defect kinds it had not seen, and on the capsules worse than the patch memory for them.
- Loose parts in varying poses were the hardest case for every method; fixing the presentation comes before choosing a model.
- A 20% change in lighting multiplied the cost of several set-ups, the classifier's included, and pushed {NABOVE} of twelve above the cost of no inspection. Thresholds must be re-checked after any change at the station.

The images were reduced in resolution and the methods simplified to run on a small computer, so the absolute costs are pessimistic, while the supervised results are best cases for known defect kinds. The model is available for download so that a plant can rerun the comparison on its own images.

<strong>Competing interests.</strong> The author's firm, Chmltech Ltd., provides AI and digital adoption consulting services to small and mid-sized firms. Two of the references are the author's own papers in this journal.

<strong>Use of AI.</strong> Claude (Anthropic) assisted in writing the model, drawing the figures and drafting the text. The author set the questions and the method and checked the results.
"""

_NAME = {"pcb1": "Circuit board (PCB1)", "capsules": "Capsules", "cashew": "Cashew", "macaroni1": "Macaroni"}
_SCENE = {"pcb1": "One complex object", "capsules": "Several loose objects", "cashew": "One object", "macaroni1": "Four aligned objects"}
_KINDS = {"pcb1": 4, "capsules": 5, "cashew": 8, "macaroni1": 6}     # distinct labels in VisA's image_anno.csv
_KMAX = str(max(_RJ["ks"]))
_oc = lambda c, k, m: _R[c]["oneclass"][str(k)][m]
_sp = lambda c, M: _R[c]["supervised"][str(M)]
_f0 = lambda x: f"{x:.0f}"
_a = lambda x: f"{x:.2f}"
_pm = lambda d, q, fmt=_f0: f"{fmt(d[q])} ± {fmt(d[q + '_sd'])}"
_NOINSP = 1000 * _RJ["prevalence"] * _RJ["escape_cost"]
_T1 = "\n".join(f"| {_NAME[c]} | {_SCENE[c]} | {_KINDS[c]} | {_R[c]['n_train']} | {_R[c]['n_test_good']} | {_R[c]['n_test_bad']} |" for c in _CL)
_T3 = "\n".join(f"| {_NAME[c]} | {_a(_oc(c, _KMAX, 'GOLD')['auroc'])} | {_pm(_oc(c, _KMAX, 'GOLD'), 'cost')} | {_a(_oc(c, _KMAX, 'PATCH')['auroc'])} | "
                f"{_pm(_oc(c, _KMAX, 'PATCH'), 'cost')} | {100 * _oc(c, _KMAX, 'PATCH')['frr']:.1f}% | {100 * _oc(c, _KMAX, 'PATCH')['miss']:.0f}% | {_pm(_oc(c, 5, 'PATCH'), 'cost')} |" for c in _CL)
_T4 = "\n".join(f"| {_NAME[c]} | " + " | ".join(_pm(_sp(c, M), 'cost') for M in _RJ["ms"]) + f" | {_a(_sp(c, 20)['auroc'])} | {_f0(_oc(c, _KMAX, 'PATCH')['cost'])} |" for c in _CL)
_UN = {c: _R[c]["unseen"] for c in _CL}
_um = lambda c, q: 100 * np.mean([v[q] for v in _UN[c].values()])
_T5 = "\n".join(f"| {_NAME[c]} ({len(_UN[c])}) | {_um(c, 'miss_unseen'):.0f}% | {_um(c, 'miss_seen'):.0f}% | {_um(c, 'miss_patch'):.0f}% |" for c in _CL)
_gold_all = [_oc(c, k, "GOLD")["cost"] for c in _CL for k in _RJ["ks"]]
_frr = [100 * _oc(c, _KMAX, "PATCH")["frr"] for c in _CL]
_D = lambda c, cond, m: _R[c]["drift"][cond][m]
_win5 = [c for c in _CL if _sp(c, 5)["cost"] < 0.9 * _oc(c, _KMAX, "PATCH")["cost"]]
_names_low = {"pcb1": "the circuit board", "capsules": "the capsules", "cashew": "the cashew", "macaroni1": "the macaroni"}
_list = lambda xs: ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else xs[0]
_three = ("pcb1", "cashew", "macaroni1")
_above = [(c, m) for c in _CL for m in ("PATCH", "GOLD", "SUP") if _D(c, "brighter_20pct", m)["cost"] > _NOINSP]
_double = [(c, m) for c in _CL for m in ("PATCH", "GOLD", "SUP") if _D(c, "brighter_20pct", m)["cost"] > 2 * _D(c, "none", m)["cost"] and (c, m) not in _above]
_shiftmax = max(100 * (_D(c, "shift_8px_rot3deg", m)["cost"] / _D(c, "none", m)["cost"] - 1) for c in _CL for m in ("PATCH", "SUP"))
_words = {0: "none", 1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}
_pmc = [_oc(c, _KMAX, "PATCH")["cost"] for c in _CL]; _s20 = [_sp(c, 20)["cost"] for c in _three]
_sub = dict(T1=_T1, T3=_T3, T4=_T4, T5=_T5, KMAX=_KMAX, ESC=_f0(_RJ["escape_cost"]), NOINSP=_f0(_NOINSP),
            GOLDALLLO=_f0(min(_gold_all)), GOLDALLHI=_f0(max(_gold_all)), FRRLO=f"{min(_frr):.1f}", FRRHI=f"{max(_frr):.1f}",
            WIN5LIST=_list([_names_low[c] for c in _win5]), AUCS20MIN=_a(min(_sp(c, 20)["auroc"] for c in _three)),
            HUMAN=_f0(1000 * _RJ["prevalence"] * 0.20 * _RJ["escape_cost"]),
            HUMANFULL=_f0(1000 * ((1 - _RJ["prevalence"]) * 0.35 + _RJ["prevalence"] * 0.20 * _RJ["escape_cost"])),
            PMLO=_f0(min(_pmc)), PMHI=_f0(max(_pmc)), S20LO=_f0(min(_s20)), S20HI=_f0(max(_s20)),
            MISSLO=_f0(min(100 * _oc(c, _KMAX, "PATCH")["miss"] for c in _CL)), MISSHI=_f0(max(100 * _oc(c, _KMAX, "PATCH")["miss"] for c in _CL)),
            AUCRANGE3=f"{min(_oc(c, _KMAX, 'PATCH')['auroc'] for c in _three):.2f} to {max(_oc(c, _KMAX, 'PATCH')['auroc'] for c in _three):.2f}",
            NABOVE=_words[len(_above)], NDOUBLE=_words[len(_double)], SHIFTMAX=_f0(_shiftmax))
for c in _CL:
    _sub.update({f"AUC_P_{c}": _a(_oc(c, _KMAX, "PATCH")["auroc"]), f"C_P_{c}": _f0(_oc(c, _KMAX, "PATCH")["cost"]),
                 f"C_G_{c}": _f0(_oc(c, _KMAX, "GOLD")["cost"]), f"AUC_P5_{c}": _a(_oc(c, 5, "PATCH")["auroc"]),
                 f"C_P5_{c}": _f0(_oc(c, 5, "PATCH")["cost"]), f"MISS_P_{c}": _f0(100 * _oc(c, _KMAX, "PATCH")["miss"]),
                 f"C_S5_{c}": _f0(_sp(c, 5)["cost"]), f"C_S20_{c}": _f0(_sp(c, 20)["cost"]), f"C_S50_{c}": _f0(_sp(c, 50)["cost"]),
                 f"AUC_S20_{c}": _a(_sp(c, 20)["auroc"]), f"HALF5_{c}": _f0(_sp(c, 5)["at_half_cost"]),
                 f"US_{c}": f"{_um(c, 'miss_unseen'):.0f}", f"S_{c}": f"{_um(c, 'miss_seen'):.0f}", f"PM_{c}": f"{_um(c, 'miss_patch'):.0f}",
                 f"D_P_none_{c}": _f0(_D(c, "none", "PATCH")["cost"]), f"D_P_bright_{c}": _f0(_D(c, "brighter_20pct", "PATCH")["cost"]),
                 f"D_G_none_{c}": _f0(_D(c, "none", "GOLD")["cost"]), f"D_G_bright_{c}": _f0(_D(c, "brighter_20pct", "GOLD")["cost"]),
                 f"D_S_none_{c}": _f0(_D(c, "none", "SUP")["cost"]), f"D_S_bright_{c}": _f0(_D(c, "brighter_20pct", "SUP")["cost"]),
                 f"DFRR_{c}": _f0(100 * _D(c, "brighter_20pct", "PATCH")["frr"]), f"DSFRR_{c}": _f0(100 * _D(c, "brighter_20pct", "SUP")["frr"])})
for _k in sorted(_sub, key=len, reverse=True): BODY = BODY.replace("{" + _k + "}", _sub[_k])

ABSTRACT = (
    "Most small plants inspect products by eye, and automated inspection seems to need pictures of defects that a good "
    "process rarely makes. This paper compares three ways to automate visual inspection on cost, using four products of "
    "Amazon's public VisA image set: a golden-image comparison, a patch-memory anomaly detector in the style of PatchCore that "
    "learns from good parts only, and a supervised classifier trained on a few defect pictures. All three set their reject "
    "threshold on good parts alone and are scored on the cost of escaped defects and false rejects at a 1% defect rate. The "
    "patch memory cost less than the golden image on every product and marked where each defect lay, but at that strict "
    f"threshold it still missed many defects: its cost was {_sub['PMLO']} to {_sub['PMHI']} per 1,000 parts against {_sub['NOINSP']} with no "
    "inspection. Twenty defect pictures let the supervised classifier cut the cost by more than half on three products; it "
    "was weaker on defect kinds absent from its training pictures. Loose parts in varying poses were the hardest case for every "
    f"method, and a 20% change in lighting multiplied the cost of several set-ups, pushing {_sub['NABOVE']} of twelve above the cost "
    "of no inspection. For a small plant the sequence is: fix the presentation, start a patch memory from good parts, "
    "photograph every reject, and re-check thresholds after any change at the station.")
