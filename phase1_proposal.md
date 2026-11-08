# Phase 1 — Project Proposal

## AI-Powered IoT Network Anomaly Detection & Cloud Monitoring

**Course:** ML 402331 — IoT Machine Learning Project  
**Student:** Hasan Aloreidi  
**Student ID:** 2220016  
**Instructor:** Dr. Mohammad Bany Taha  
**Semester:** Fall 2026/2027  
**Track:** Hardware  
**Team:** Individual project, with instructor approval

## 1. Project Idea and Intended User

This project proposes a low-cost network monitoring system for
small authorized IoT laboratory networks. A Raspberry Pi will
collect network traffic metadata, extract numerical features,
and run a trained machine learning model locally.

The intended user is a student or laboratory administrator who
needs to identify unusual traffic patterns. AWS integration will
provide remote monitoring and storage of selected alerts.
The system will report suspicious activity for human review.

## 2. Problem Statement

Small IoT networks can generate unusual traffic because of
device faults, configuration errors, or suspicious activity.
Manually reviewing network traffic is time-consuming.

This project will investigate whether lightweight machine learning
models can distinguish normal traffic from controlled abnormal
scenarios using aggregated metadata. Data collection will take
place in an authorized laboratory with a documented capture setup.

## 3. Research Question

How effectively can lightweight machine learning models distinguish
normal traffic from controlled abnormal scenarios using aggregated
network metadata, as measured by test-set F1-score, abnormal-class
recall, and inference latency on a Raspberry Pi?

## 4. Machine Learning Task

The primary task is supervised binary classification.

- Target labels: normal and abnormal.
- Planned features: packet count, total bytes, average packet size,
  and number of distinct destination ports per fixed time window.
- Baseline: Logistic Regression.
- Ensemble models: Random Forest and Gradient Boosting.
- Advanced models: SVM and DBSCAN.

Supervised classifiers will be evaluated using accuracy, precision,
recall, F1-score, and a confusion matrix. DBSCAN will be evaluated
separately as an unsupervised method for identifying unusual patterns.
## 5. Data Collection and Validation Plan

The Raspberry Pi will run a laboratory service and capture metadata
from traffic sent directly to or from that service. A laptop will
generate authorized test traffic over the local network.

Observations will use non-overlapping five-second windows.
At least 500 labeled observations will be collected across multiple
sessions, covering normal activity and controlled abnormal scenarios.

Normal scenarios will include periodic requests and routine file
transfers. Abnormal scenarios will include bounded bursts of requests
and limited connection attempts to several ports on the Raspberry Pi.

A separate scenario log will record session identifiers, start and
end times, and the intended scenario. Labels will be assigned from
this log. Windows spanning scenario transitions will be excluded.
Labels will describe the controlled experimental conditions.

The CSV dataset will contain the planned numerical features, a label,
a timestamp, and a session identifier. Timestamps and session identifiers
will support validation and will be excluded from model inputs.

Data checks will cover missing values, invalid measurements, and
accidentally repeated records. Identical feature values in separate
valid windows will be retained.

Training and test data will be separated by collection session.
Preprocessing will be fitted only on training data. Five-fold
cross-validation will use training-session groups, with sufficient
independent sessions collected to support the split.

Collection will retain aggregated metadata only. Packet payloads,
passwords, and private messages will be excluded. Controlled tests
will use owned or explicitly authorized devices.
## 6. Tools and Implementation Plan

Development will begin on Windows 11 using Python, VS Code,
a virtual environment, and Git. NumPy and pandas will support
data preparation, Matplotlib will provide plots, and scikit-learn
will support model training and evaluation.

The Phase 1 starter notebook uses the public Diabetes dataset
for an introductory Linear Regression experiment. It will also
be verified in Google Colab.

The Raspberry Pi is planned for purchase and setup in Phase 2.
It will run Raspberry Pi OS, collect network metadata into CSV,
and later perform local inference.

The implementation will follow four milestones:

1. Phase 1: proposal, references, component budget, starter notebook,
   and GitHub repository.
2. Phase 2: device setup, labeled data collection, preprocessing,
   baseline evaluation, and the required regularization comparison.
3. Phase 3: learning curves, ensemble models, hyperparameter tuning,
   feature importance, and improved data.
4. Phase 4: advanced models, final model selection, live deployment,
   final report, and demonstration video.

AWS IoT Core and MQTT are planned for sending selected monitoring
events to the cloud. Cloud services will be configured after the
local pipeline works, with restricted permissions and billing alerts.
## 7. Hardware and Preliminary Budget

| Component | Purpose | Estimated cost (JOD) |
|---|---|---:|
| Raspberry Pi 4 Model B, 4GB | Collection and local inference | 50–159 |
| Compatible 15W USB-C power supply | Stable device power | 10 |
| 32GB microSD card | Operating system and data | 8 |
| Ethernet cable | Local network connection | 3 |
| USB microSD reader, if required | Operating system installation | 4 |
| Existing Windows laptop and router | Development and laboratory network | 0 |
| Total preliminary estimate | Including an optional card reader | 75–184 |

The board price range reflects advertised Jordanian retailer prices
checked on 8 November 2026. Both listings showed unavailable stock.
Accessory amounts are provisional planning allowances.
The budget will be updated using an available supplier quotation
before purchase. Existing suitable accessories will be reused.

Board price sources:
- https://ghanimjo.com/shop/raspberry-pi-4-model-b-4gb-ram/
- https://mikroelectron.com/product/me-3703
## 8. Related Work

Mirsky et al. [1] introduced Kitsune, an online network intrusion
detection system using an ensemble of autoencoders. Their evaluation
included Raspberry Pi deployment. This supports investigating
resource-conscious detection on a small local device.

Meidan et al. [2] proposed N-BaIoT, which uses network behavior
snapshots and deep autoencoders to detect IoT botnet activity.
Their laboratory evaluation involved nine commercial IoT devices.
This motivates collecting metadata that describes device behavior.

Doshi, Apthorpe, and Feamster [3] studied machine learning detection
of DDoS traffic from consumer IoT devices. They emphasized features
informed by IoT network behavior. This motivates careful feature
selection for the proposed laboratory experiment.

The proposed project will compare lightweight models on independently
collected laboratory data and measure detection performance and
Raspberry Pi inference latency. Its evaluation will be limited to
the devices and controlled scenarios included in the experiment.

## 9. References

[1] Y. Mirsky, T. Doitshman, Y. Elovici, and A. Shabtai,
"Kitsune: An Ensemble of Autoencoders for Online Network Intrusion
Detection," NDSS, 2018.
https://arxiv.org/abs/1802.09089

[2] Y. Meidan et al., "N-BaIoT: Network-based Detection of IoT Botnet
Attacks Using Deep Autoencoders," 2018.
https://arxiv.org/abs/1805.03409

[3] R. Doshi, N. Apthorpe, and N. Feamster, "Machine Learning DDoS
Detection for Consumer Internet of Things Devices," 2018.
https://arxiv.org/abs/1804.04159
## 10. Individual Contribution and AI Assistance

| Student | Contribution |
|---|---|
| Hasan Aloreidi — 2220016 | Project planning, development environment setup, starter notebook implementation and execution, and proposal preparation. |

AI assistance was used to explain concepts, suggest code and
documentation drafts, and help troubleshoot setup issues.
The student executed the starter notebook and reviewed its outputs.
All submitted material remains subject to student review and understanding.