import gradio as gr
import pandas as pd

# Load the CSV file
df = pd.read_csv("usda_nutrition_data.csv")
df.fillna("N/A", inplace=True)

# Prepare the list of food names
food_names = sorted(df['Food Name'].unique().tolist())

# Function to return nutrition info
def get_nutrition(food_name):
    row = df[df['Food Name'] == food_name]
    if row.empty:
        return "Food item not found."
    
    result = f"**Nutrition Info for {food_name}:**\n\n"
    for col in row.columns:
        if col != "Food Name":
            result += f"- {col}: {row.iloc[0][col]}\n"
    return result

# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("## 🍽️ FitNourish – Food Nutrition Search")

    dropdown = gr.Dropdown(choices=food_names, label="Select a food item")
    output = gr.Markdown()

    dropdown.change(fn=get_nutrition, inputs=dropdown, outputs=output)

demo.launch()
