import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt



st.title("📊 Student Result Analysis System")

upload_file=st.file_uploader("Upload Student Data CSV",type=["csv"])

if upload_file is not None:
    data=pd.read_csv(upload_file)

    columns_required=['StudentID','Name','GPA','Major','Gender','AttendanceRate']
    if all(col in data.columns for col in columns_required):
        st.success("✅ File uploaded successfully!")
        
        data.columns=data.columns.str.strip() 


           
        data["Grade"] = np.where(data["GPA"] >= 9.5, "A",
                    np.where(data["GPA"] >= 8.5, "B",
                    np.where(data["GPA"] >= 7.0, "C", "D")))
        
    

        # ---function to change index:


        def add_serial_number(df):
            df = df.reset_index(drop=True)    
            df.index = df.index + 1            
            df.index.name = "S.No"             
            return df


        # Top 3 students by GPA  overall
        Top3=data.nlargest(3, "GPA")[["StudentID","Name", "Major", "GPA"]]
        Top3=add_serial_number(Top3)






        # -- topper from each stream
        topper_per_major = data.loc[data.groupby("Major")["GPA"].idxmax(), ["StudentID", "Name","Major", "GPA"]]
        topper_per_major=add_serial_number(topper_per_major)



            
            


        # --- 100% attendance student this year: 
        attendance=data[data["AttendanceRate"]>90.0][["StudentID", "Name","Major","AttendanceRate"]].sort_values(by="AttendanceRate", ascending=False)
        attendance=add_serial_number(attendance)




                

        if st.checkbox("Show Raw Data"):    # if check box ticked then show raw data:
            st.dataframe(data)





        st.subheader("🏆 Overall Toppers")
        st.dataframe(Top3)



        st.subheader("🏅 Toppers by Major")
        st.dataframe(topper_per_major)


        st.subheader("Most Regular Students This Semester")
        st.dataframe(attendance)

        # --------- Graphs:

        # using scatter chart of streamlit
        st.subheader("Average GPA per Major")
        st.scatter_chart(data.groupby('Major')['GPA'].mean())



        st.subheader("📚 Students per Major")
        st.bar_chart(data['Major'].value_counts())



    else:
        st.error("❌ Missing required columns. Please upload a valid CSV.")


               