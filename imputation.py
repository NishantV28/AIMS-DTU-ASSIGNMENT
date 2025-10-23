import numpy as np 
import pandas as pd

#creating dataset
df=pd.DataFrame({
    'Name':['kartik','Ayush','Nishant','Shyam','Yukti'],
    'Age':[25,40,np.nan,25,np.nan]
})
print(df)

#for mean
df['Age']=df['Age'].fillna(df['Age'].mean())
print("mean imputed dataframe \n ",df) 

#for median
df=pd.DataFrame({
    'Name':['kartik','Ayush','Nishant','Shyam','Yukti'],
    'Age':[25,40,np.nan,25,np.nan]
})
df['Age']=df['Age'].fillna(df['Age'].median())
print("median imputed dataframe \n",df)

#for mode
df=pd.DataFrame({
    'Name':['kartik','Ayush','Nishant','Shyam','Yukti'],
    'Age':[25,40,np.nan,25,np.nan]
})
df['Age']=df['Age'].fillna(df['Age'].mode()[0])
print("mode imputed dataframe \n",df)
