import os
import glob
import re

workspace = r"c:\Users\ASUS\OneDrive - Institut Teknologi Sepuluh Nopember\Dokumen\002_Working\Book Project for my everything"
qmd_files = glob.glob(os.path.join(workspace, "**", "*.qmd"), recursive=True)

# Keyword to Canonical Reference Mapping
valid_refs = {
    "Wasserman": "- Wasserman, L. *All of Statistics: A Concise Course in Statistical Inference*.",
    "Nonparametric Statistics": "- Larry Wasserman. *All of Nonparametric Statistics*.",
    "Kallenberg": "- Kallenberg, O. *Foundations of Modern Probability*.",
    "Rencher": "- Rencher, A. C., & Schaalje, G. B. *Linear Models in Statistics (Second Edition)*.",
    "Montgomery": "- Douglas C. Montgomery. *Introduction to Statistical Quality Control (Eighth Edition)*.",
    "Cochran": "- Cochran, W. G. *Sampling Techniques (Third Edition)*.",
    "Scheaffer": "- Scheaffer, R. L., Mendenhall III, W., Ott, R. L., & Gerow, K. *Elementary Survey Sampling (Seventh Edition)*.",
    "Cowles": "- Cowles, E. L., & Nelson, E. *An Introduction to Survey Research, Volume I*.",
    "Latpate": "- Latpate, R., Kshirsagar, J., Gupta, V. K., & Chandra, G. *Advanced Sampling Methods*.",
    "Casella": "- Casella, G., & Berger, R. L. *Statistical Inference (Second Edition)*.",
    "Hogg": "- Hogg, R. V., McKean, J. W., & Craig, A. T. *Introduction to Mathematical Statistics, Eighth Edition*.",
    "Ramachandran": "- Ramachandran, K. M., & Tsokos, C. P. *Mathematical Statistics with Applications*.",
    "United Nations": "- United Nations Development Programme (UNDP). *Human Development Report 1995*.",
    "Del Moral": "- Pierre Del Moral, Spiridon Penev. *Stochastic Processes: From Applications to Theory*.",
    "Greene": "- William H. Greene. *Econometric Analysis (Fifth Edition)*.",
    "Baltagi": "- Badi H. Baltagi. *Econometric Analysis of Panel Data (Third Edition)*.",
    "Econometrics of panel data regression": "- Badi H. Baltagi. *Econometric Analysis of Panel Data (Third Edition)*.",
    "Cunningham": "- Scott Cunningham. *Causal Inference: The Mixtape*.",
    "Chernozhukov": "- Victor Chernozhukov, Christian Hansen, Nathan Kallus, Martin Spindler, Vasilis Syrgkanis. *Applied Causal Inference Powered by ML and AI*.",
    "Wager": "- Stefan Wager. *Causal Inference: A Statistical Learning Approach*.",
    "Johnson, Dean": "- Richard A. Johnson, Dean W. Wichern. *Applied Multivariate Statistical Analysis, Sixth Edition*.",
    "Agresti": "- Alan Agresti. *Categorical Data Analysis (Second Edition)*.",
    "agresti": "- Alan Agresti. *Categorical Data Analysis (Second Edition)*.",
    "Christensen": "- Ronald Christensen. *Log-Linear Models and Logistic Regression (Second Edition)*.",
    "Kleinbaum": "- David G. Kleinbaum, Mitchel Klein. *Survival Analysis: A Self-Learning Text, Third Edition*.",
    "Shumway": "- Robert H. Shumway and David S. Stoffer. *Time Series Analysis and Its Applications: With R Examples (Third Edition)*.",
    "Kuhn": "- Max Kuhn, Kjell Johnson. *Applied Predictive Modeling*.",
    "Hastie": "- Trevor Hastie, Robert Tibshirani, Jerome Friedman. *The Elements of Statistical Learning: Data Mining, Inference, and Prediction, Second Edition*.",
    "Gareth James": "- Gareth James, Daniela Witten, Trevor Hastie, Robert Tibshirani, Jonathan Taylor. *An Introduction to Statistical Learning*.",
    "James, G": "- Gareth James, Daniela Witten, Trevor Hastie, Robert Tibshirani, Jonathan Taylor. *An Introduction to Statistical Learning*.",
    "Deisenroth": "- Marc Peter Deisenroth, A. Aldo Faisal, and Cheng Soon Ong. *Mathematics for Machine Learning*.",
    "Bischl": "- Bernd Bischl, Raphael Sonabend, Lars Kotthoff, Michel Lang (Editors). *Applied Machine Learning Using mlr3 in R*.",
    "Abbott": "- Dean Abbott. *Applied Predictive Analytics*.",
    "Baddeley": "- Adrian Baddeley, Ege Rubak, Rolf Turner. *Spatial Point Patterns: Methodology and Applications with R*.",
    "Haining": "- Robert Haining. *Spatial Data Analysis: Theory and Practice*.",
    "Fotheringham": "- A. Stewart Fotheringham, Chris Brunsdon, Martin Charlton. *Geographically Weighted Regression*.",
    "Gelman": "- Andrew Gelman, John B. Carlin, Hal S. Stern, David B. Dunson, Aki Vehtari, Donald B. Rubin. *Bayesian Data Analysis, Third edition*.",
    "McElreath": "- Richard McElreath. *Statistical Rethinking: A Bayesian Course with Examples in R and Stan, Second Edition*.",
    "Wüthrich": "- Mario V. Wüthrich, Michael Merz. *Statistical Foundations of Actuarial Learning and its Applications*.",
    "Wuthrich": "- Mario V. Wüthrich, Michael Merz. *Statistical Foundations of Actuarial Learning and its Applications*.",
    "Actuarial Learning and its Applications": "- Mario V. Wüthrich, Michael Merz. *Statistical Foundations of Actuarial Learning and its Applications*.",
    "Giraud": "- Christophe Giraud. *Introduction to High-Dimensional Statistics*.",
    "Fernandez-Lozano": "- Carlos Fernandez-Lozano. *Statistical Inference from High Dimensional Data*.",
    "High dimesional statistics.pdf": "- Christophe Giraud. *Introduction to High-Dimensional Statistics*.",
    "Machine Learning: A Probabilistic Perspective": "- Kevin P. Murphy. *Machine Learning: A Probabilistic Perspective*.",
    "Probabilistic Machine Learning: An Introduction": "- Kevin P. Murphy. *Probabilistic Machine Learning: An Introduction*.",
    "Probabilistic Machine Learning: Advanced Topics": "- Kevin P. Murphy. *Probabilistic Machine Learning: Advanced Topics*.",
    "Goodfellow": "- Ian Goodfellow, Yoshua Bengio, Aaron Courville. *Deep Learning*.",
    "Dive into Deep Learning": "- Aston Zhang, Zachary C. Lipton, Mu Li, and Alexander J. Smola. *Dive into Deep Learning*.",
    "Jurafsky": "- Daniel Jurafsky, James H. Martin. *Speech and Language Processing: An Introduction to Natural Language Processing, Computational Linguistics, and Speech Recognition with Language Models (Third Edition draft)*.",
    "Prince, S. J. D. (2012)": "- Simon J.D. Prince. *Computer vision: models, learning and inference*.",
    "Peter Müller and Abel Rodriguez": "- Peter Müller and Abel Rodriguez. *Nonparametric Bayesian Inference*.",
    "Peter Müller, Riten Mitra": "- Peter Müller, Riten Mitra. *Bayesian Nonparametric Inference - Why and How*."
}

# Negative keywords indicating hallucinations
hallucinations = [
    "Rosidi", "General R and Python", "Design and Analysis of Experiments", "Bureau of Statistics Guidelines",
    "CRAN Machine Learning Task View", "CRAN Spatial Task View", "CRAN Optimization Task View", "CRAN SpatioTemporal Task View",
    "CRAN Task View", "SPDE Gitbook", "General Nonparametric Bayesian theory", "An Introduction to Optimization Algorithms",
    "Understanding Deep Learning", "Dynamic Time Series", "Interpretable Machine Learning: A Guide for Making Black Box Models Explainable"
]

def process_qmd(fpath):
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()

    if "## References" not in content:
        return

    parts = content.split("## References")
    pre_text = parts[0]
    ref_text = parts[-1]
    
    lines = ref_text.strip().split('\n')
    new_refs = []
    seen = set()
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Check for hallucinations
        is_hal = False
        for hal in hallucinations:
            if hal.lower() in line.lower():
                is_hal = True
                break
        if is_hal:
            continue
        
        # Match with valid ref
        matched = False
        for kw, canon in valid_refs.items():
            if kw.lower() in line.lower():
                if canon not in seen:
                    new_refs.append(canon)
                    seen.add(canon)
                matched = True
                break
        
        # If it didn't match anything, it's an unrecognized line, maybe keep it?
        # The prompt says strictly from catalog. If it's a bullet point and doesn't match valid_refs, we should drop it unless we missed it.
        # But let's check if it starts with a dash or asterisk.
        if not matched and line.startswith(("-", "*")):
            pass # dropping unrecognized bullet points to ensure no hallucinations
            
    # Write back
    if len(new_refs) > 0:
        final_content = pre_text + "## References\n\n" + "\n".join(new_refs) + "\n"
    else:
        final_content = pre_text.rstrip() + "\n" # Remove references section completely

    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(final_content)

for fpath in qmd_files:
    process_qmd(fpath)
