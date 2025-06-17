import gradio as gr
import pandas as pd

# Load the CSV file
df = pd.read_csv("fitnourish_combined_data.csv")
df.fillna("N/A", inplace=True)

# Print columns to verify
print("Available columns:", df.columns)

# Make sure column name is correct: 'Food Name'
if 'Food Name' not in df.columns:
    raise ValueError("Column 'Food Name' not found in CSV!")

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
    gr.Markdown("## 🍽️ FitNourish – Food Nutrition Finder")
    
    dropdown = gr.Dropdown(choices=food_names, label="Select a food item")
    output = gr.Markdown()

    dropdown.change(fn=get_nutrition, inputs=dropdown, outputs=output)

demo.launch()
