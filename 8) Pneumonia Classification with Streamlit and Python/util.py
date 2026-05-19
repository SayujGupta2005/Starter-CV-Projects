import base64
import streamlit as st
from PIL import ImageOps,Image
import numpy as np

def set_background(image):...

def classify(image,model,class_names):
    image = image.resize((224,224))
    ImageOps.fit(image,(224,224),Image.Resampling.LANCZOS)
    image = np.asarray(image)
    normalised_array=(image.astype(np.float32)/127.5)-1
    
    data=np.ndarray(shape=(1,224,224,3),dtype=np.float32)
    data[0]=normalised_array
    pred=model.predict(data)
    index=np.argmax(pred)
    class_name=class_names[index]
    return class_name,pred[0][index]