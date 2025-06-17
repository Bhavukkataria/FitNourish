import gradio as gr
import pandas as pd
import difflib

# Load the merged dataset
df = pd.read_csv("fitnourish_combined_data.csv")
df.fillna("N/A", inplace=True)

# 🧠 Hinglish alias mapping
alias_map = {
    "dahi": "Yogurt",
    "chawal": "Rice",
    "aloo": "Potato",
    "paneer": "Paneer",
    "roti": "Chapati",
    "rajma": "Kidney beans",
    "anda": "Egg",
    "poha": "Flattened rice",
    "ragi": "Finger Millet (Ragi)",
    "bajra": "Pearl Millet (Bajra)",
    "jowar": "Sorghum (Jowar)",
    "dal": "Lentils",
    "chaach": "Buttermilk",
    "ghee": "Ghee",
    "haldi": "Turmeric"
    # Add more as needed
}

# 🍱 Smart search function
def get_nutrition(query):
    query = query.strip().lower()
    
    # Step 1: Check alias map
    mapped_name = alias_map.get(query)

    # Step 2: Exact or fuzzy match
    if mapped_name:
        match = df[df['Food Name'].str.lower() == mapped_name.lower()]
    else:
        close = difflib.get_close_matches(query, df['Food Name'].str.lower().tolist(), n=1, cutoff=0.4)
        if not close:
            return "❌ Food item not found."
        match = df[df['Food Name'].str.lower() == close[0]]

    if match.empty:
        return "❌ Food item not found."

    # Step 3: Display formatted result
    row = match.iloc[0]
    result = f"### 🧾 Nutrition Info for: **{row['Food Name']}**\n\n"
    for col in df.columns:
        if col != "Food Name":
            result += f"- **{col}**: {row[col]}\n"
    return result

# 🖥️ Gradio interface
with gr.Blocks() as demo:
    gr.Markdown("## 🥗 FitNourish – Smart Food Nutrition Finder")
    gr.Markdown("Type in English or Hinglish (e.g. `dahi`, `paneer`, `ragi`, or `egg`)")

    textbox = gr.Textbox(label="🔍 Enter food name", placeholder="e.g. dahi, egg, roti...")
    output = gr.Markdown()

    textbox.submit(fn=get_nutrition, inputs=textbox, outputs=output)

demo.launch()
