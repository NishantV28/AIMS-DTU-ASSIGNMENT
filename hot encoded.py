import pandas as pd
#creating dataset
data_dict={'College':['IIT bombay','IIT Kanpur','DTU','IIT Roorkee',"IIT Kanpur"]}
df=pd.DataFrame(data_dict)
print(df)
Colleges=df['College'].unique()
print(Colleges)
new_df=pd.DataFrame(0,index=df.index,columns=df['College'].unique())
print(new_df)

# one-hot end encoding
i=0
for college in df['College']:
  new_df.loc[i,college]=1
  i+=1
print(new_df)

one_hot_encode_df=pd.concat([df,new_df],axis=1)
print(one_hot_encode_df)