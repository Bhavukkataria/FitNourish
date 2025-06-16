import gradio as gr
import pandas as pd

# Load your USDA data
df = pd.read_csv("usda_nutrition_data.csv")

# Clean up columns if needed
df.fillna("N/A", inplace=True)

# Correct column name based on your file
food_names = sorted(df['Food Name'].unique().tolist())

# Function to return nutrition info
def get_nutrition(food_name):
    row = df[df['Food Name'] == food_name]
    if row.empty:
        return "Food item not found."

    result = f"**Nutrition Info for {food_name}:**\n\n"
    for col in row.columns:
        if col != "Food Name":
            result += f"- {col.capitalize()}: {row.iloc[0][col]}\n"
    return result

# Function to update dropdown based on search
import difflib

def search_food(query):
    # Get best match even if spelling is a little off
    matches = difflib.get_close_matches(query, food_names, n=5, cutoff=0.4)
    if matches:
        return matches
    return ["No matches found"]

# Gradio interface
with gr.Blocks() as demo:
    gr.Markdown("## 🍽️ FitNourish – Food Nutrition Search")
    
    search = gr.Textbox(label="🔍 Search food name", placeholder="e.g., rice, chicken, hummus...")
    dropdown = gr.Dropdown(choices=food_names, label="Or select from the list")
    output = gr.Markdown()

    search.change(fn=search_food, inputs=search, outputs=dropdown)
    dropdown.change(fn=get_nutrition, inputs=dropdown, outputs=output)

demo.launch()
