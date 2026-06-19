from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np
import os

app = FastAPI(title="Nexus Pro Intelligence")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Startup Data In-Memory Cache ──
df_global = pd.DataFrame()
cached_records = []
cached_ai_reports = {"reports": []}

filepath = "smart.csv"
if os.path.exists(filepath):
    try:
        df_global = pd.read_csv(filepath)
        df_global.columns = [c.strip().lower() for c in df_global.columns]
        # Pre-serialize the records list to bypass runtime processing overhead
        cached_records = df_global.replace({np.nan: None}).to_dict(orient='records')
        
        # Pre-calculate the AI metrics and reports once
        avg_sleep = df_global['sleep_hours'].mean()
        high_screen_users = len(df_global[df_global['daily_screen_time_hours'] > 8])
        
        cached_ai_reports = {
            "reports": [
                {
                    "topic": "User Wellbeing & Sleep Patterns",
                    "finding": f"The average user is sleeping only {avg_sleep:.1f} hours per night.",
                    "recommendation": "Users are likely experiencing fatigue. We suggest implementing a 'Night Shift' mode that automatically dims the screen and blocks notifications after 10:00 PM to help users recover better sleep quality.",
                    "color": "#00f2ff"
                },
                {
                    "topic": "High Digital Engagement Risk",
                    "finding": f"We detected {high_screen_users} users spending more than 8 hours daily on their devices.",
                    "recommendation": "This level of usage is linked to digital burnout. To improve retention and user health, the app should trigger a 'Take a Break' notification every 2 hours of continuous usage to encourage physical activity.",
                    "color": "#bc13fe"
                },
                {
                    "topic": "Addiction Management Strategy",
                    "finding": "Behavioral patterns suggest a 'Severe' addiction level in specific user segments.",
                    "recommendation": "To manage this, we recommend introducing 'Digital Zen' sessions—short mindfulness or meditation modules that unlock rewards if the user stays off social media for specific time windows.",
                    "color": "#00ff41"
                }
            ]
        }
    except Exception as e:
        print(f"Error loading and caching smart.csv at startup: {e}")

@app.get("/")
async def root():
    return {"message": "Nexus API is running! Please open http://localhost:8501 in your browser to view the Streamlit dashboard."}

@app.get("/full_data")
async def get_full_data():
    # Returns instantly in microseconds (no disk read, no pandas processing)
    return cached_records

@app.get("/ai_advisor")
async def get_ai_advisor():
    # Returns instantly in microseconds
    return cached_ai_reports
