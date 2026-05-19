## Model will be used after creating it from Teachable machine
## To run type 'streamlit run main.py' in terminal
from keras.models import load_model
import streamlit as st
from PIL import Image
from util import classify
# Set Title
st.title('Pneumonia Classification')
# Set Header
st.header('Please upload an image of chest xray')
# Upload File
file=st.file_uploader('',type=['jpeg','jpg','png'])
#Load Classifier model
model=load_model('./keras_model.h5')

#load class names
with open('labels.txt', 'r') as f:
    class_names = [line[:-1].split(' ') for line in f.readlines()]
    f.close()
    
#Display image
if file is not None:
    image=Image.open(file).convert('RGB')
    st.image(image,use_column_width=True)
    
#Classify
class_nm,confidence=classify(image,model,class_names)

#Write Classification
st.write("##{}".format(class_nm))
st.write("### score: {}".format(confidence))
