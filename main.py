
import streamlit as st
import langchain_helper as lch


st.title(" Pets Name Generator")

animal_type = st.sidebar.selectbox(
    "What is your pet?", 
        ("Dog", "Cat", "Hamster", "Parrot", "Squirrel", "Rabbit", "Cow")
    )


animal_labels = {
    "Dog": "What color is your dog?",
    "Cat": "What color is your cat?",
    "Hamster": "What color is your hamster?",
    "Parrot": "What color is your Parrot?",
    "Squirrel": "What color is your Squirrel?",
    "Rabbit": "What color is your Rabbit?",
    "Cow": "What color is your cow?",
}

#  slidebar to select animal color
pet_color = st.sidebar.text_area(
    label=animal_labels[animal_type],
    max_chars=20
)

# with st.sidebar:
#     openai_api_key = st.text_input("GOOGLE_API_KEY", key="langchain_search_api_key_openai", type="password")
#     "[Get an Gemini API key](https://platform.openai.com/account/api-keys)"
#     "[View the source code](https://github.com/rishabkumar7/pets-name-langchain/tree/main)"

#  After seetting the color 
if pet_color:
    # if not GOOGLE_API_KEY:
    #   st.info("Please add your OpenAI API key to continue.")
    #   st.stop()
 
    response = lch.generate_pet_name(animal_type, pet_color )

    st.text(response)
    
    # response = lch.generate_pet_name(animal_type, pet_color )
    # st.text(response['pet_name'])
         
     