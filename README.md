# 🚴 Bicycle vs. Motorcycle Classifier with SageMaker

This project demonstrates a full **machine learning workflow** on **Amazon SageMaker** using the **CIFAR-100 dataset**.  
We build, train, deploy, monitor, and automate an image classification model that distinguishes **bicycles** from **motorcycles**.

---

## 📑 Workflow Overview

1. **Data Preparation**  
   - Extract CIFAR-100 dataset  
   - Convert to images and upload to **Amazon S3**  

2. **Model Training**  
   - Train an image classification model with **SageMaker**  
   - Store model artifacts in S3  

3. **Deployment & Monitoring**  
   - Deploy to a real-time SageMaker endpoint  
   - Enable **Model Monitor** with data capture  
   - Track predictions and detect drift  

4. **Automation (MLOps)**  
   - Use **AWS Lambda** for inference and threshold checks  
   - Orchestrate workflows with **AWS Step Functions**  
   - Automate retraining & monitoring  

5. **Testing & Evaluation**  
   - Run inference on sample images  
   - Batch test with Step Functions  
   - Visualize captured predictions over time  

---

## ⚙️ Setup

### Prerequisites
- AWS account with SageMaker, S3, Lambda, and Step Functions access  
- Python 3.x environment  

### Install dependencies
```bash
pip install requirements.txt
```
