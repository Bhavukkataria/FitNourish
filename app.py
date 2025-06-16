import gradio as gr
import pandas as pd

# Load the CSV file
df = pd.read_csv("usda_nutrition_data.csv")
df.fillna("N/A", inplace=True)

# Rename column for simplicity
if 'Food Name' not in df.columns:
    raise ValueError("Column 'Food Name' not found in CSV!")
df.rename(columns={'Food Name': 'food_name'}, inplace=True)

# ✅ Define aliases
alias_map = {
    "dahi": "Yogurt, plain, whole milk",
    "paneer": "Cheese, paneer",
    "chaach": "Buttermilk",
    "murgi": "Chicken, broilers or fryers, meat only, raw",
    "chawal": "Rice, white, long-grain, regular, raw, unenriched",
    "roti": "Bread, chapati",
    "anda": "Egg, whole, raw, fresh",
    "chana": "Chickpeas, mature seeds, raw",
    "dal": "Lentils, raw",
    "aloo": "Potatoes, raw"
    # Add more aliases as needed
}

# Get dropdown list
food_names = sorted(df['food_name'].unique().tolist())

# Function to return nutrition info
def get_nutrition(food_input):
    # Convert input to lowercase for matching
    food_input = food_input.strip().lower()
    
    # Check if it's an alias
    official_name = alias_map.get(food_input, None)
    
    # If not alias, try to match from data directly
    if not official_name:
        matches = df[df['food_name'].str.lower().str.contains(food_input)]
        if not matches.empty:
            official_name = matches.iloc[0]['food_name']
        else:
            return "❌ Food item not found."

    row = df[df['food_name'] == official_name]
    if row.empty:
        return "❌ Food item not found."

    result = f"**Nutrition Info for {official_name}:**\n\n"
    for col in row.columns:
        if col != "food_name":
            result += f"- {col}: {row.iloc[0][col]}\n"
    return result

# Gradio Interface
with gr.Blocks() as demo:
    gr.Markdown("## 🍽️ FitNourish – Food Nutrition Finder")

    search = gr.Textbox(label="🔍 Type a food name (e.g. dahi, anda, roti)")
    output = gr.Markdown()

    search.submit(fn=get_nutrition, inputs=search, outputs=output)

demo.launch()
