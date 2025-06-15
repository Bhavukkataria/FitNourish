import gradio as gr
import pandas as pd

# Load your USDA nutrition data
df = pd.read_csv("usda_nutrition_data.csv")

# Clean food names for easy matching
df["Food Name"] = df["Food Name"].str.lower()

# Search function
def search_food(food_name):
    food_name = food_name.strip().lower()
    match = df[df["Food Name"].str.contains(food_name)]

    if match.empty:
        return "Food not found. Please try another name."

    result = match.iloc[0]
    return (
        f"🍽 **Food**: {result['Food Name'].title()}\n"
        f"🔥 **Calories**: {result['Calories']} kcal\n"
        f"💪 **Protein**: {result['Protein (g)']} g\n"
        f"🥑 **Fat**: {result['Fat (g)']} g\n"
        f"🍞 **Carbs**: {result['Carbohydrates (g)']} g"
    )

# Gradio UI
demo = gr.Interface(
    fn=search_food,
    inputs=gr.Textbox(label="Enter Food Name"),
    outputs="markdown",
    title="🍎 FitNourish Nutrition Checker",
    description="Type a food name to see its nutritional value. Built using USDA data."
)

demo.launch()
