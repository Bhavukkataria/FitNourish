import gradio as gr
import pandas as pd
import diffllib

# Load merged dataset
df = pd.read_csv("fitnourish_combined_data.csv")
df.fillna("N/A", inplace=True)

# Alias dictionary: Hinglish → English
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
}

# Smart nutrition search function
def get_nutrition(query):
    if not query or not isinstance(query, str):
        return "❌ Please enter or select a food item."

    query = query.strip().lower()

    # Step 1: Hinglish alias check
    mapped = alias_map.get(query)

    # Step 2: Exact or fuzzy match
    if mapped:
        match = df[df['Food Name'].str.lower() == mapped.lower()]
    else:
        match_list = difflib.get_close_matches(query, df['Food Name'].str.lower().tolist(), n=1, cutoff=0.4)
        if not match_list:
            return "❌ Food item not found."
        match = df[df['Food Name'].str.lower() == match_list[0]]

    if match.empty:
        return "❌ Food item not found."

    row = match.iloc[0]
    result = f"### 🧾 Nutrition Info for: **{row['Food Name']}**\n\n"
    for col in df.columns:
        if col != "Food Name":
            result += f"- **{col}**: {row[col]}\n"
    return result

# Dropdown food names
food_names = sorted(df['Food Name'].unique().tolist())

# Gradio UI with both inputs
with gr.Blocks() as demo:
    gr.Markdown("## 🥗 FitNourish – Smart Food Nutrition Finder")
    gr.Markdown("You can **type** a food name (like `dahi`, `ragi`, `egg`) or **select** from the list.")

    with gr.Row():
        search_box = gr.Textbox(label="🔍 Type food name", placeholder="e.g. dahi, egg, roti...")
        dropdown = gr.Dropdown(choices=food_names, label="📋 Or select a food")

    output = gr.Markdown()

    search_box.submit(fn=get_nutrition, inputs=search_box, outputs=output)
    dropdown.change(fn=get_nutrition, inputs=dropdown, outputs=output)

demo.launch()
