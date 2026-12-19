# 🌍 CarbonLens India

**An AI-powered carbon footprint coach built for Indian households.**
Aligned with **UN SDG 13: Climate Action**. Built as part of the Lenovo x Bharat Cares AI internship capstone.

[🔗 **Live demo:** _add your Streamlit link here_
](https://carbonlens-india.streamlit.app/)
---

## 📌 Problem Statement
Most people in India do not know how much CO₂ their daily life produces, so they do not know what to change. Existing carbon calculators use global averages (US/Europe) and give generic advice that does not fit Indian electricity, cooking (LPG), transport (autos, metro, scooters) and food habits.

## 🎯 Objective
Help individuals measure, understand and reduce their monthly carbon footprint using India-specific emission factors and AI-generated, practical advice.

## 💡 Solution
The user enters monthly electricity, LPG, travel and diet details. CarbonLens India:
1. Calculates the footprint using Indian emission factors
2. Compares it with the Indian per-person average (~160 kg CO₂e/month)
3. Tracks monthly history and predicts next month's footprint with machine learning
4. Gives personalised advice from an AI coach, in 6 languages

## ✨ Features
| Feature | Description |
|---|---|
| Footprint calculator | Electricity, LPG, 6 travel modes (car, bike, auto, bus, metro, flight) and diet |
| India comparison | Shows how you compare with the Indian average, plus "trees needed" to offset |
| Visual dashboard | Pie chart of emission sources and a bar chart versus average |
| Trend and prediction | Saves monthly data and predicts next month using Linear Regression |
| AI Coach | Google Gemini gives practical, affordable tips with estimated CO₂ savings |
| Multilingual | Advice in English, Hindi, Tamil, Telugu, Marathi and Bengali |
| Works offline of AI | Rule-based tips still work without an API key |

## 🧮 How it works
```
CO₂ (kg) = activity amount × emission factor
```
Example: 200 kWh electricity × 0.71 kg/kWh = 142 kg CO₂e.
Emission factors are stored in `data/emission_factors.csv` and are approximate. Please verify them with official sources (CEA CO₂ Baseline Database for the Indian grid, IPCC, DEFRA) before any serious use.

## 🛠️ Tech Stack
- **Language:** Python
- **Web app:** Streamlit
- **Data and ML:** Pandas, scikit-learn (Linear Regression)
- **Charts:** Plotly
- **Generative AI:** Google Gemini API (free tier)

## 🚀 Installation and Usage
```bash
git clone https://github.com/YOUR_USERNAME/carbonlens-india.git
cd carbonlens-india
pip install -r requirements.txt

# Optional: enable the AI Coach (get a free key at aistudio.google.com)
set GEMINI_API_KEY=your_key          # Windows
export GEMINI_API_KEY=your_key       # Mac / Linux

python -m streamlit run app.py
```
Open `http://localhost:8501` in your browser.

## 🧪 Sample Input
| Field | Value |
|---|---|
| Electricity | 150 kWh |
| LPG | 0.5 cylinder |
| Car (petrol) | 200 km |
| Metro / train | 40 km |
| Diet | Non-veg |

Result: about 241 kg CO₂e per month, well above the Indian average of 160 kg.

## 📁 Project Structure
```
carbonlens-india/
├── app.py                      # Streamlit interface
├── carbon.py                   # Footprint calculation and rule-based tips
├── ai_coach.py                 # Gemini AI advice
├── data/emission_factors.csv   # India-specific emission factors
├── requirements.txt
└── README.md
```

## 📸 Screenshots
<img width="1920" height="1020" alt="Screenshot 2026-12-19 091526" src="https://github.com/user-attachments/assets/40f2fcf0-1165-497d-8cb4-b941cf2ed947" />

<img width="1920" height="1020" alt="image" src="https://github.com/user-attachments/assets/81fbf472-d97f-4118-a657-ef8eccd7d088" />

<img width="1920" height="1020" alt="image" src="https://github.com/user-attachments/assets/41bbd479-a1e7-4717-96f2-99a744aafe48" />

```

## 🔮 Future Scope
- Electricity bill scanning with OCR to fill units automatically
- State-wise grid emission factors
- Mobile app version and WhatsApp bot
- Household and community leaderboards
- Carbon-saving goals, streaks and reminders

## ⚠️ Limitations
Emission factors are approximate averages, and results are estimates meant for awareness, not official carbon accounting.

## 👤 Author
**Mohammad Sufiyan Shajahan Shaikh** · [LinkedIn]https://www.linkedin.com/in/mohammad-sufiyan-shaikh-39266634a?utm_source=share_via&utm_content=profile&utm_medium=member_android · [GitHub](https://github.com/sufiyan24comp-maker)
