"""
Methodological note on GBD-informed disease definitions

The Global Burden of Disease (GBD) Study provides standardised
definitions for the classification and quantification of disease
burden. However, defining the scope of research relevant to a
particular disease is inherently less clear-cut and involves
a degree of judgement.

For example, although deaths attributable to gestational diabetes
are not classified as diabetes mellitus deaths in the GBD cause
hierarchy, we considered research on gestational diabetes relevant
to diabetes mellitus, given its clinical relationship with diabetes
and the substantially increased risk of subsequent type 2 diabetes.

Therefore, the disease-specific descriptions provided below should
be understood as GBD-informed operational definitions for literature
screening, rather than strict reproductions of GBD case definitions
or cause-of-death coding rules.

Consistent with this broader conceptual framework, the screening
prompt explicitly encompasses "the disease itself, its preclinical
states, complications, diagnosis, prognosis, or management".

This approach was intended to capture clinically relevant research
across the disease continuum, rather than impose the mutually
exclusive classification required for cause-of-death attribution.

Accordingly, a publication may be relevant to more than one disease
category when it substantively addresses multiple diseases.
"""




import pandas as pd
from dashscope import Generation
import os
from tqdm import tqdm

# Step 1: Read the CSV file
csv_file_path = '/Users/jihongwei/Downloads/xxxxx.csv'
output_csv_path = '/Users/jihongwei/Downloads/xxxxx.csv'

df = pd.read_csv(csv_file_path)

# Step 2: Initialize API
api_key = os.getenv("DASHSCOPE_API_KEY")

# Step 3: GBD disease informed definitions 
gbd_definitions = {
    "Alzheimer's disease and other dementias": """
GBD Definition: Alzheimer's disease and other dementias include:
- Alzheimer's disease
- Vascular dementia
- Frontotemporal dementia
- Dementia with Lewy bodies
- Senile degeneration of brain
- Unspecified dementia
""",

    "Cirrhosis and other chronic liver diseases": """
GBD Definition: Cirrhosis and other chronic liver diseases include:
- Compensated cirrhosis (any etiology: viral hepatitis, alcohol, NASH, etc.)
- Decompensated cirrhosis (ascites, variceal hemorrhage, hepatic encephalopathy, jaundice)
- Chronic liver disease without cirrhosis (fibrosis stage 2-3, chronic hepatitis with liver damage)
- Alcoholic liver disease (steatosis, steatohepatitis, fibrosis, cirrhosis)
- Nonalcoholic fatty liver disease (NAFLD/NASH) 
""",

    "Chronic kidney disease": """
GBD Definition: Chronic kidney disease (CKD) includes:
- CKD stages 1-5 based on eGFR
- Albuminuria (≥30 mg/g creatinine) as marker of kidney damage
- CKD due to any cause: diabetes, hypertension, glomerulonephritis, etc.
- End-stage renal disease (ESRD) on dialysis or transplant
- Nephropathy from other diseases
""",

    "Colon and rectum cancer": """
GBD Definition: Colon and rectum cancer (colorectal cancer) includes:
- Malignant neoplasm of colon (cecum, appendix, ascending, transverse, descending, sigmoid colon)
- Malignant neoplasm of rectosigmoid junction
- Malignant neoplasm of rectum and anus
- Adenocarcinoma of colon or rectum
""",

    "Chronic obstructive pulmonary disease": """
GBD Definition: Chronic obstructive pulmonary disease (COPD) includes:
- Chronic bronchitis with airflow obstruction
- Emphysema (panlobular, centrilobular, paraseptal)
- Chronic obstructive airways disease
- COPD with acute exacerbation or without
- Alpha-1 antitrypsin deficiency related COPD
""",

    "COVID-19": """
GBD Definition: COVID-19 includes:
- Confirmed or probable SARS-CoV-2 infection with:
  - Acute respiratory illness (mild to critical, including pneumonia, ARDS)
  - Post-acute sequelae of COVID-19 (long COVID, PASC)
  - Multisystem inflammatory syndrome (MIS-C, MIS-A)
- COVID-19 as cause of death (U07.1, U07.2)
""",

    "Diarrheal diseases": """
GBD Definition: Diarrheal diseases include:
- Acute diarrhea (≥3 loose/watery stools per day, <14 days duration)
- Persistent diarrhea (≥14 days)
- Dysentery (bloody diarrhea)
- Infectious gastroenteritis due to any pathogen (rotavirus, norovirus, E. coli, Shigella, Salmonella, Campylobacter, Cryptosporidium, etc.)
- Intestinal infections causing diarrhea
""",

    "Diabetes mellitus": """
GBD Definition: Diabetes mellitus includes:
- Type 1 diabetes (autoimmune, insulin-dependent)
- Type 2 diabetes (non-insulin-dependent, adult-onset)
- Gestational diabetes mellitus (GDM)
- Secondary diabetes (pancreatic, endocrine, drug-induced)
- Diabetes complications (retinopathy, nephropathy, neuropathy, foot ulcers, ketoacidosis, hyperosmolar state)
""",

    "Falls": """
GBD Definition: Falls (injuries from falling) include:
- Unintentional fall from one level to another or same level
- Fall on stairs, from ladder, from building, from bed/chair, from wheelchair
- Fall on ice/slippery surface, trip over object
- Fall from horseback, from non-moving vehicle
- Fall-related fractures (hip, wrist, spine, etc.), head injury, soft tissue injury
""",

    "Hypertensive heart disease": """
GBD Definition: Hypertensive heart disease includes:
- Left ventricular hypertrophy due to hypertension
- Heart failure (congestive, acute, chronic) with hypertension as cause
- Hypertensive cardiomyopathy
- Cardiac enlargement due to hypertension
- Hypertensive heart disease with or without chronic kidney disease (if combined, both coded)
""",

    "HIV/AIDS": """
GBD Definition: HIV/AIDS includes:
- HIV seropositive (stage 0-4, based on CD4 count or clinical stage)
- AIDS-defining conditions (opportunistic infections: PJP, TB, toxoplasmosis, CMV; cancers: Kaposi sarcoma, lymphoma; wasting syndrome, dementia)
- HIV disease with associated conditions (nephropathy, neuropathy, cardiomyopathy)
- Mother-to-child HIV transmission
""",

    "Ischemic heart disease": """
GBD Definition: Ischemic heart disease (IHD) includes:
- Acute myocardial infarction (STEMI, NSTEMI)
- Chronic ischemic heart disease (angina pectoris, ischemic cardiomyopathy)
- Coronary atherosclerosis
- Coronary thrombosis or embolism not resulting in myocardial infarction
- Silent myocardial ischemia
- Post-MI complications (heart failure, rupture, aneurysm)
""",

    "Lower respiratory infections": """
GBD Definition: Lower respiratory infections (LRIs) include:
- Pneumonia (any etiology: bacterial, viral, fungal, aspiration)
- Bronchiolitis (RSV, other viruses)
- Acute bronchitis (with evidence of lower respiratory involvement)
- Community-acquired pneumonia (CAP), hospital-acquired pneumonia (HAP), ventilator-associated pneumonia (VAP)
- Influenza with pneumonia
""",

    "Tracheal, bronchus, and lung cancer": """
GBD Definition: Tracheal, bronchus, and lung cancer includes:
- Malignant neoplasm of trachea
- Malignant neoplasm of bronchus (mainstem, lobar, segmental)
- Malignant neoplasm of lung (non-small cell: squamous, adenocarcinoma, large cell; small cell lung cancer)
- Pancoast tumor
- Lung cancer in situ
""",

    "Malaria": """
GBD Definition: Malaria includes:
- Plasmodium falciparum malaria (uncomplicated, severe: cerebral malaria, severe anemia, respiratory distress, acute kidney injury, shock)
- Plasmodium vivax malaria
- Plasmodium ovale, malariae, knowlesi infections
- Mixed malaria species infections
- Relapsing malaria (P. vivax, P. ovale)
- Congenital malaria
""",

    "Neonatal disorders": """
GBD Definition: Neonatal disorders include (first 28 days of life):
- Preterm birth complications (respiratory distress syndrome, intraventricular hemorrhage, necrotizing enterocolitis, apnoea)
- Birth asphyxia and hypoxic-ischemic encephalopathy (HIE)
- Neonatal sepsis and other infections (pneumonia, meningitis, necrotizing enterocolitis)
- Neonatal jaundice (kernicterus, pathological hyperbilirubinemia)
- Low birth weight (LBW, VLBW, ELBW)
- Other neonatal conditions (feeding problems, temperature instability, metabolic disorders)
""",

    "Road injuries": """
GBD Definition: Road injuries (public road traffic accidents) include:
- Pedestrian injured in collision with motor vehicle (2-wheel, 3-wheel, 4+ wheel), bicycle, animal-drawn vehicle
- Cyclist injured (bicycle, non-motorized tricycle) in collision with motor vehicle, pedestrian, animal, fixed object
- Motorcyclist injured (motorcycle, moped, scooter, motorized tricycle, ATV)
- Motor vehicle occupant injured (car, van, truck, bus) - driver or passenger
- Other road vehicle occupant (tram, streetcar, special vehicle)
- Non-collision road injury (fall from vehicle, rollover without collision, ejected from vehicle)
- Road injury with unspecified vehicle type
- Sequelae of road injuries (late effects)
""",

    "Self-harm": """
GBD Definition: Self-harm (intentional self-inflicted injury) includes:
- Suicide by any method: poisoning (drugs, pesticides, other chemicals), hanging/suffocation, drowning, firearm, cutting/piercing, jumping from height or in front of moving object, burning, electrocution
- Self-poisoning/intoxication with suicidal intent
- Self-inflicted non-fatal injury requiring medical attention (parasuicide, suicide attempt)
- Deliberate self-harm by any means
""",

    "Stomach cancer": """
GBD Definition: Stomach (gastric) cancer includes:
- Malignant neoplasm of stomach (cardia, fundus, body, antrum, pylorus, lesser/greater curvature)
- Gastric adenocarcinoma (intestinal type, diffuse type)
- Linitis plastica
- Gastroesophageal junction cancer (coded here unless esophageal origin specified)
""",

    "Stroke": """
GBD Definition: Stroke (cerebrovascular disease) includes:
- Ischemic stroke (large artery, small vessel/ lacunar, cardioembolic, cryptogenic, other determined etiology)
- Intracerebral hemorrhage (deep, lobar, brainstem, cerebellar)
- Subarachnoid hemorrhage (aneurysmal, non-aneurysmal perimesencephalic)
- Cerebral venous sinus thrombosis
- Sequelae of stroke (late effects, chronic deficits)
- Stroke in perinatal period
""",

    "Tuberculosis": """
GBD Definition: Tuberculosis (TB) includes:
- Pulmonary tuberculosis (microbiologically confirmed or clinically diagnosed, with or without cavitation)
- Extrapulmonary tuberculosis (lymph node, pleural, CNS/meningeal, miliary, bone/joint, genitourinary, abdominal, pericardial, laryngeal, ocular)
- Drug-susceptible TB (first-line treatment responsive)
- Drug-resistant TB (MDR-TB, XDR-TB, RR-TB)
- Latent tuberculosis infection (LTBI) WITHOUT active disease (EXCLUDED - not a disease outcome)
"""
}

# Step 4: Add a new column for results
df['is_ai_application'] = None

# Step 5: Process each row
for idx, row in tqdm(df.iterrows(), total=len(df), desc="Checking AI application to disease"):
    
    title = row.get('title', '')
    abstract = row.get('abstract', '')
    disease = row.get('std_name', '')
    key = row.get('Key', '')
    
    # Skip if both title and abstract are missing
    if pd.isna(title) and pd.isna(abstract):
        print(f"Warning: Row {idx} (Key: {key}) has no title or abstract - marking as No")
        df.at[idx, 'is_ai_application'] = 'No'
        continue
    
    # Fill missing values with empty string
    title = str(title) if not pd.isna(title) else ''
    abstract = str(abstract) if not pd.isna(abstract) else ''
    disease = str(disease) if not pd.isna(disease) else ''
    
    # Get GBD definition for this disease, or use generic definition if not found
    gbd_definition = gbd_definitions.get(disease, f"""
GBD Definition for {disease}: This condition was informed by Global Burden of Disease (GBD) standard case definitions. 
EXCLUDE: Related conditions that are clinically distinct, animal models, in vitro studies without human disease outcomes, risk factor studies without disease diagnosis.
""")
    
    # Combine title and abstract
    pub_text = f"Title: {title}\nAbstract: {abstract}"
    
    # Construct the prompt with GBD definitions
    messages = [
        {"role": "system", "content": f"""You are an expert in medical literature review and Global Burden of Disease (GBD) study methodology.

Your task: Determine if this publication applies Artificial Intelligence (AI), Machine Learning (ML), or Large Language Models (LLM) to study the disease: {disease}

{gbd_definition}

Decision criteria:
1. YES only if BOTH conditions are met:
   a) The publication uses AI/ML/LLM methods (machine learning, deep learning, CNN, RNN, LSTM, Transformer, SVM, Random Forest, XGBoost, NLP, LLM, computer vision, reinforcement learning, etc.)
   b) The outcome/disease studied matches the GBD definition above (the disease itself, its preclinical states, complications, diagnosis, prognosis, or management)

2. NO if:
   a) The study uses only traditional statistics (logistic regression, t-test, chi-square, ANOVA, correlation, linear regression without ML extension)
   b) The study is a protocol, review, or commentary without original AI application

Answer only 'yes' or 'no'. """},
        {"role": "user", "content": pub_text}
    ]
    
    try:
        response = Generation.call(
            model="qwen-plus", # or "deepseek-v3.2" (note: on Alibaba Cloud Bailian/Model Studio, deepseek-v3.2 has now been replaced by v4.1 flash)
            messages=messages,
            result_format='message',
            temperature=0,
            api_key=api_key
        )
        
        if not response or not hasattr(response, 'output'):
            print(f"Warning: Empty response for row {idx} (Key: {key}) - marking as No")
            df.at[idx, 'is_ai_application'] = 'No'
            continue
            
        answer = response.output.choices[0].message.content.lower().strip()
        
        if answer == 'yes':
            df.at[idx, 'is_ai_application'] = 'Yes'
            print(f"Row {idx}: YES - {disease}")
        elif answer == 'no':
            df.at[idx, 'is_ai_application'] = 'No'
            print(f"Row {idx}: NO - {disease}")
        else:
            print(f"Warning: Unexpected answer '{answer}' for row {idx} - marking as No")
            df.at[idx, 'is_ai_application'] = 'No'
            
    except Exception as e:
        print(f"Error processing row {idx} (Key: {key}): {str(e)} - marking as No")
        df.at[idx, 'is_ai_application'] = 'No'

# Step 6: Save the results
df.to_csv(output_csv_path, index=False)

# Print summary statistics
print("\n" + "="*60)
print("Processing Complete!")
print("="*60)
print(f"Output saved to: {output_csv_path}")
print(f"Total rows processed: {len(df)}")
print(f"\nResults summary:")
summary = df['is_ai_application'].value_counts()
print(summary)
if 'Yes' in summary:
    print(f"\nYes percentage: {summary['Yes'] / len(df) * 100:.2f}%")
else:
    print("\nYes percentage: 0.00%")

# Save summary file
summary_path = output_csv_path.replace('.csv', '_summary.csv')
summary_df = df[['Key', 'std_name', 'title', 'is_ai_application']]
summary_df.to_csv(summary_path, index=False)
print(f"\nSummary (Key, std_name, title, is_ai_application) saved to: {summary_path}")






