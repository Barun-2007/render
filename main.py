import streamlit as st
import pickle as p
import pandas as pd
import requests as r
st.title("Recommendor system")
mov_dict=p.load(open('m.pkl','rb'))
cs=p.load(open('cs.pkl','rb'))
mov=pd.DataFrame(mov_dict)
def poster(id):
    res=r.get(f"https://api.themoviedb.org/3/movie/{id}?api_key=a36f1cb45ea3dd29a592accb9bfa5f2a&language=en-US")
    data=res.json()
    return "https://image.tmdb.org/t/p/w500"+data['poster_path']
def recommend(movie):
    idx=mov[mov['title']==movie].index[0]
    dist=cs[idx]
    movies_list=sorted(list(enumerate(dist)),reverse=True,key=lambda x:x[1])[1:6]
    rec_mov=[]
    rec_poster=[]
    for i in movies_list:
        rec_mov.append(mov.iloc[i[0]].title)
        rec_poster.append(poster(mov.iloc[i[0]].id))
    return rec_mov,rec_poster
sel=st.selectbox(
    'Select movie which you want to be recommended',mov['title'].values
)
if st.button('Recommend'):
    names,poster=recommend(sel)
    col1,col2,col3,col4,col5=st.columns(5)
    with col1:
        st.text(names[0])
        st.image(poster[0])
    with col2:
        st.text(names[1])
        st.image(poster[1])
    with col3:
        st.text(names[2])
        st.image(poster[2])
    with col4:
        st.text(names[3])
        st.image(poster[3])
    with col5:
        st.text(names[4])
        st.image(poster[4])
