import pandas as pd
dataset = {'phone_Company':['nokia','Samsung','redmi','poco','Iphone'],'Review':['Poor','Average','Good','Excellent','Good']}
df = pd.DataFrame(dataset)
print(df)
new_df = pd.DataFrame(0,index=df.index,columns=['Review_Ordinal'])
print(new_df)
ordinal_encode_df=pd.concat([df,new_df],axis=1)
print(ordinal_encode_df)

j=1
new_dict={}
for i in df['Review'].unique():
  new_dict[i]=j
  j+=1
print(new_dict)     
 
i=0
for f in df['Review']:
  ordinal_encode_df.loc[i,'Review_Ordinal']=new_dict[f]
  i+=1

print(ordinal_encode_df)