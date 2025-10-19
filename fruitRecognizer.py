import streamlit as st
import keras.preprocessing.image 
import load_img, img_to_array
import numpy as np
import requests

from bs4 import BeautifulSoup
from PIL import Image
from keras.models import load_model


model = load_model('FV.h5')
labels = {'apple': 0, 'banana': 1, 'beetroot': 2, 'bell pepper': 3, 'cabbage': 4, 'capsicum': 5, 'carrot': 6, 'cauliflower': 7, 'chilli pepper': 8, 'corn': 9, 'cucumber': 10, 'eggplant': 11, 'garlic': 12, 'ginger': 13, 'grapes': 14, 'jalepeno': 15, 'kiwi': 16, 'lemon': 17, 'lettuce': 18, 'mango': 19, 'onion': 20, 'orange': 21, 'paprika': 22, 'pear': 23, 'peas': 24, 'pineapple': 25, 'pomegranate': 26, 'potato': 27, 'raddish': 28, 'soy beans': 29, 'spinach': 30, 'sweetcorn': 31, 'sweetpotato': 32, 'tomato': 33, 'turnip': 34, 'watermelon': 35}
vegetables = ['Beetroot', 'Cabbage', 'Capsicum', 'Carrot', 'Cauliflower', 'Corn', 'Cucumber', 'Eggplant', 'Garlic', 'Ginger', 'Lettuce', 'Onion', 'Potato', 'Raddish', 'Lettce', 'Peas', 'Spinach', 'Sweet Corn', 'Sweet Potato', 'Tomato', 'Turnip']


def fetchCalories(prediction):
    url = 'https://www.google.com/search?q=calories in ' + prediction
    req = requests.get(url).text
    scrap = BeautifulSoup(req, 'html.parser')
    calories = scrap.find("div", class_="BNeawe iBp4i AP7Wnd".text)
    return calories


def processed_image(img_path):
    img = load_img(img_path, target_size=(224,224,3))
    img=mg_to_array(img)
    img=img/255
    img=np.expand_dims(img,[0])
    answer=model.predict(img)
    y_class = answer.argmax(axis=-1)
    print(y_class)
    y = " ".join(str(x) for x in y_class)
    y = int(y)
    res = labels[y]
    print(res)
    return res.capitalize()

def run():
    #img1 = Image;open('./meta/logo1.png')
    #img1 = img1.resize((350,350))
    # st.image(img1,use_column_width=False)
    st.title("Fruits and Vegetable Calorie")
    #st/markdown('''<h4 style='text-align: left; color: # d73b5c;'>* Data is basically unsafe_allow_html=True)
    img_file = st.file_uploader("Upload your image", type=["jpg", "png"])
    if img_file is not None:
        img = Image.open(img_file).resize((250,250))
        st.image(img,use_colmn_width=False)
        save_image_path = './upload_images/'+img_file.name
        with open(save_image_path, "wb") as f:
            f.write(img_file.getbuffer())

    #if st.button("Predict"):
    if img_file is not None:
        result= processed_image(save_image_path)
        print(result)
        if result in vegetables:
            st.info('Category : Vegetables')
        else:
            st.info('Category: Fruit')
        st.success("predicted : "+result)
        cal = fetch_calories(result)
        st.warning(cal+'(100 grams)')

run()


