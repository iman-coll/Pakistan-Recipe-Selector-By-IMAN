import streamlit as st

st.set_page_config(page_title="Pakistani Recipe Selector", page_icon="🍛")

recipes = {
    "Biryani": {
        "ingredients": ["basmati rice", "chicken", "yogurt", "onions", "tomatoes", "ginger", "garlic", "green chilies", "coriander", "mint", "cumin", "coriander powder", "turmeric", "ghee", "saffron"],
        "instructions": """1. Marinate chicken with yogurt, ginger, garlic, and spices.\n2. Parboil rice with whole spices.\n3. Layer marinated chicken and rice in a pot, add saffron and ghee.\n4. Cook on low heat (dum) for 20-25 minutes."""
    },
    "Nihari": {
        "ingredients": ["beef", "ginger", "garlic", "onions", "flour", "ghee", "red chili powder", "turmeric", "cumin", "coriander", "ginger paste", "salt"],
        "instructions": """1. Cook beef with ginger, garlic, and spices in water for 4-5 hours.\n2. Add flour mixed with water to thicken the stew.\n3. Garnish with ginger, green chilies, and coriander."""
    },
    "Daal Chawal": {
        "ingredients": ["yellow lentils", "rice", "onions", "tomatoes", "ginger", "garlic", "cumin", "turmeric", "red chili powder", "coriander", "ghee"],
        "instructions": """1. Cook lentils with turmeric, salt, and water until soft.\n2. Temper with cumin, onions, ginger, and garlic.\n3. Serve with boiled rice and garnish with coriander."""
    }
}

ingredient_to_recipe = {}
for recipe_name, data in recipes.items():
    for ingredient in data["ingredients"]:
        ingredient_to_recipe.setdefault(ingredient, []).append(recipe_name)

st.title("🍛 Pakistani Recipe Selector")
st.write("Select an ingredient to find matching Pakistani recipes.")

selected_ingredient = st.selectbox("Choose an ingredient:", options=sorted(ingredient_to_recipe.keys()))

if selected_ingredient:
    matching_recipes = ingredient_to_recipe[selected_ingredient]
    st.subheader(f"Recipes containing '{selected_ingredient}':")
    for recipe_name in matching_recipes:
        with st.expander(f"📜 {recipe_name}", expanded=True):
            st.write("**Ingredients:**")
            st.write(", ".join(recipes[recipe_name]["ingredients"]))
            st.write("**Instructions:**")
            st.markdown(recipes[recipe_name]["instructions"])
