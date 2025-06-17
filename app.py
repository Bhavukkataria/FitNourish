import gradio as gr
import pandas as pd
import difflib
import matplotlib.pyplot as plt

# 1️⃣  Load combined data
df = pd.read_csv("fitnourish_combined_data.csv")
df.fillna("N/A", inplace=True)

# 2️⃣  Hinglish / alias map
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

food_names = sorted(df["Food Name"].unique().tolist())

# 3️⃣  Helper: find best‑match row
def find_food(query: str):
    q = query.strip().lower()
    # alias check
    mapped = alias_map.get(q)
    if mapped:
        row = df[df["Food Name"].str.lower() == mapped.lower()]
        if not row.empty:
            return row.iloc[0]
    # fuzzy best match
    matches = difflib.get_close_matches(q, df["Food Name"].str.lower(), n=1, cutoff=0.4)
    if matches:
        row = df[df["Food Name"].str.lower() == matches[0]]
        if not row.empty:
            return row.iloc[0]
    return None

# 4️⃣  Evaluation helpers
def verdict(row, goal):
    cal   = float(row["Calories"])
    prot  = float(row["Protein (g)"])
    fat   = float(row["Fat (g)"])
    carbs = float(row["Carbohydrates (g)"])

    if goal == "High‑Protein" and prot >= 15:
        return "✅ Good high‑protein choice 💪"
    if goal == "Low‑Fat" and fat <= 5:
        return "✅ Low‑fat friendly 🥗"
    if goal == "Bulking" and cal >= 300:
        return "✅ Calorie‑dense for bulking 🍚"
    if goal == "Cutting" and cal <= 150:
        return "✅ Low‑calorie cutting option 🥦"
    return "ℹ️ Fits general diet"

def macro_chart(row):
    labels = ["Calories", "Protein (g)", "Fat (g)", "Carbs (g)"]
    values = [
        float(row["Calories"]),
        float(row["Protein (g)"]),
        float(row["Fat (g)"]),
        float(row["Carbohydrates (g)"])
    ]
    fig, ax = plt.subplots()
    ax.bar(labels, values)
    ax.set_ylabel("Amount")
    ax.set_title("Macro Breakdown")
    for i, v in enumerate(values):
        ax.text(i, v + max(values)*0.02, f"{v:.1f}", ha='center')
    plt.tight_layout()
    return fig

# 5️⃣  Main inference fn
def show_nutrition(text_in, dropdown_in, goal):
    # Decide input priority: use textbox if filled, otherwise dropdown
    query = text_in.strip() if text_in.strip() else dropdown_in

    if not query:
        return "❌ Please enter or select a food item.", None

    row = find_food(query)
    if row is None:
        return f"❌ Food item not found: `{query}`", None

    # markdown table
    md = f"### **{row['Food Name']}**  \n"
    md += f"*Source:* {row['Source']}  \n\n"
    md += "| Nutrient | Value |\n|---|---|\n"
    md += f"| Calories | {row['Calories']} kcal |\n"
    md += f"| Protein | {row['Protein (g)']} g |\n"
    md += f"| Fat | {row['Fat (g)']} g |\n"
    md += f"| Carbs | {row['Carbohydrates (g)']} g |\n\n"
    md += verdict(row, goal)

    return md, macro_chart(row)


# 6️⃣  Build Gradio interface
with gr.Blocks() as demo:
    gr.Markdown("## 🥗 **FitNourish** – Smart Food Nutrition with Gym Goals")

    with gr.Row():
        txt = gr.Textbox(label="🔍 Type food (English or Hinglish)", placeholder="e.g. dahi, paneer, egg")
        drop = gr.Dropdown(choices=food_names, label="📋 Or pick from list")

    goal = gr.Radio(
        choices=["None", "High‑Protein", "Low‑Fat", "Bulking", "Cutting"],
        value="None",
        label="🏋️ Goal Filter"
    )

    out_md  = gr.Markdown()
    out_fig = gr.Plot()

    txt.submit(fn=show_nutrition, inputs=[txt, drop, goal], outputs=[out_md, out_fig])
    drop.change(fn=show_nutrition, inputs=[txt, drop, goal], outputs=[out_md, out_fig])
    goal.change(fn=show_nutrition, inputs=[txt, drop, goal], outputs=[out_md, out_fig])

demo.launch()
