import streamlit as st
from PIL import Image
from keras.preprocessing.image import load_img, img_to_array
import numpy as np
from keras.models import load_model
import requests
from bs4 import BeautifulSoup

model = load_model('/Users/indiguana/Fruit_Vegetable_Recognition/JH.h5')
labels_swap = {'apple': 0, 'banana': 1, 'beetroot': 2, 'bell pepper': 3, 'burger': 4, 'butter_naan': 5, 'cabbage': 6, 'capsicum': 7, 'carrot': 8, 'cauliflower': 9, 'chai': 10, 'chapati': 11, 'chilli pepper': 12, 'chole_bhature': 13, 'corn': 14, 'cucumber': 15, 'dal_makhani': 16, 'dhokla': 17, 'eggplant': 18, 'fried_rice': 19, 'garlic': 20, 'ginger': 21, 'grapes': 22, 'idli': 23, 'jalebi': 24, 'jalepeno': 25, 'kaathi_rolls': 26, 'kadai_paneer': 27, 'kiwi': 28, 'kulfi': 29, 'lemon': 30, 'lettuce': 31, 'mango': 32, 'masala_dosa': 33, 'momos': 34, 'onion': 35, 'orange': 36, 'paani_puri': 37, 'pakode': 38, 'paprika': 39, 'pav_bhaji': 40, 'pear': 41, 'peas': 42, 'pineapple': 43, 'pizza': 44, 'pomegranate': 45, 'potato': 46, 'raddish': 47, 'samosa': 48, 'soy beans': 49, 'spinach': 50, 'sweetcorn': 51, 'sweetpotato': 52, 'tomato': 53, 'turnip': 54, 'watermelon': 55}

labels = {v: k for k, v in labels_swap.items()}

fruits = ['apple', 'banana', 'bell pepper', 'chilli pepper', 'grapes', 'jalepeno', 'kiwi', 'lemon', 'mango', 'orange',
          'paprika', 'pear', 'pineapple', 'pomegranate', 'watermelon']
vegetables = ['beetroot', 'cabbage', 'capsicum', 'carrot', 'cauliflower', 'corn', 'cucumber', 'eggplant', 'ginger',
              'lettuce', 'onion', 'peas', 'potato', 'raddish', 'soy beans', 'spinach', 'sweetcorn', 'sweetpotato',
              'tomato', 'turnip']

def fetch_calories(prediction):
    try:
        url = 'https://www.google.com/search?&q=calories per hundred grams in ' + prediction
        req = requests.get(url).text
        scrap = BeautifulSoup(req, 'html.parser')
        calories = scrap.find("div", class_="BNeawe iBp4i AP7Wnd").text
        return calories
    except Exception as e:
        st.error("I was not able to find the calories :(")
        print(e)


def processed_img(img_path):
    img = load_img(img_path, target_size=(224, 224, 3))
    img = img_to_array(img)
    img = img / 255
    img = np.expand_dims(img, [0])
    answer = model.predict(img)
    y_class = answer.argmax(axis=-1)
    print(y_class)
    y = " ".join(str(x) for x in y_class)
    y = int(y)
    res = labels[y]
    print(res)
    return res.capitalize()

def run():
    st.title("Fruits, Vegetables, and Food Recognizer")
    img_file = st.file_uploader("Choose an Image", type=["jpg", "png"])
    if img_file is not None:
        img = Image.open(img_file).resize((250, 250))
        st.image(img, use_column_width=False)
        save_image_path = './upload_images/' + img_file.name
        with open(save_image_path, "wb") as f:
            f.write(img_file.getbuffer())

        # if st.button("Predict"):
        if img_file is not None:
            result = processed_img(save_image_path)
            print(result)
            if result in vegetables:
                st.info('**Category : Vegetables**')
            else:
                st.info('**Category : Fruit**')
            st.success("**Predicted : " + result + '**')
            cal = fetch_calories(result)
            if cal:
                st.warning('**' + cal + '(100 grams)**')




run()



