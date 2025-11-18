#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd


# In[6]:


df_ord = pd.read_csv('C:/Users/wwwfi/Desktop/el kolia/training 2/pdata/Orders.csv')
df_det = pd.read_csv('C:/Users/wwwfi/Desktop/el kolia/training 2/pdata/Details.csv')


# In[7]:


df_ord.head()


# In[8]:


df_det.head()


# In[9]:


df_ord.info()


# In[10]:


df_ord['Order Date'] = pd.to_datetime(df_ord['Order Date'], format='%d-%m-%Y').dt.strftime('%Y-%m-%d')

df_ord.head()


# In[11]:


df_ord.info()


# In[12]:


df_ord.isna().sum()


# In[13]:


df_ord.isnull().sum()


# In[14]:


df_ord.duplicated().sum() #check duplicated rows


# In[15]:


df_det.info()


# In[16]:


#check that all unique order id equals to order table rows
count = 0
for i in df_det['Order ID'].unique():
  count += 1
print(count)


# In[17]:


df_det.isnull().sum()


# In[18]:


df_ord.duplicated().sum() #check duplicated rows


# In[19]:


#check negative profit
count = 0
for i in df_det['Profit'] < 0:
  if i == True:
    count += 1
print(count)


# In[20]:


#check if we change the profit from negative to postive if it larger than 'Amount'
count = 0
for i in range(len(df_det['Profit'])):
  if df_det['Profit'][i] < 0 :
    value =  df_det['Profit'][i] * -1
    if value >= df_det['Amount'][i] :
      count += 1
print(f"number of errors : {count}")


# In[21]:


# drop the 21 error and change the other profits from -ve to +ve
for i in range(len(df_det['Profit'])):
  if df_det['Profit'][i] < 0 :
    value =  df_det['Profit'][i] * -1
    if value >= df_det['Amount'][i] :
      df_det.drop(i, inplace=True)
    else:
      df_det['Profit'][i] = value
df_det.reset_index(drop=True, inplace=True)


# In[22]:


df_det.info()


# In[23]:


#check the unique order id again and we fount that there are 6 orders droped
count = 0
for i in df_det['Order ID'].unique():
  count += 1
print(count)


# In[24]:


# drop the diffrence between order ID in both tables
uniq_id = df_det['Order ID'].unique()

for i in range(len(df_ord['Order ID'])):
  for j in range(len(uniq_id)):
    if uniq_id[j] == df_ord['Order ID'][i]:
      break
    elif j == len(uniq_id)-1:
      df_ord.drop(i, inplace=True)

df_ord.reset_index(drop=True, inplace=True)


# In[25]:


df_ord.info()


# In[26]:


#export the two ff in same file but different sheet.

pip install xlsxwriter


# In[27]:


with pd.ExcelWriter('dataset.xlsx', engine='xlsxwriter') as writer:
    df_ord.to_excel(writer, sheet_name='Orders', index=False)
    df_det.to_excel(writer, sheet_name='Details', index=False)


# In[28]:


#merge two tables
merge_df = pd.merge(df_ord, df_det, on='Order ID')
merge_df.head()


# In[29]:


merge_df.drop(columns=['Order ID','CustomerName'], inplace=True)
merge_df.head()


# In[30]:


# visualization
import matplotlib.pyplot as plt
import seaborn as sns


# In[31]:


paymentMode_count = merge_df['PaymentMode'].value_counts()
paymentMode_count = paymentMode_count.reset_index()
paymentMode_count.columns = ['PaymentMode', 'Count']

plt.pie(paymentMode_count['Count'], labels=paymentMode_count['PaymentMode'], autopct='%1.f%%')
plt.title('Payment Mode Distribution')
plt.show()


# In[52]:


plt.figure(figsize=(12, 5))
sns.lineplot(x='City', y='Profit', data=merge_df, hue='Category', marker='.')

plt.title('Profit over City')
plt.xlabel('City')
plt.ylabel('Profit')

# Rotate x-axis labels for better readability
plt.xticks(rotation=90)

# Show the plot
plt.show()


# In[37]:


city_count = merge_df['City'].value_counts()
city_count = city_count.reset_index()
city_count.columns = ['City', 'Count']
city_count['Profit'] = 0

for i in range(len(city_count['City'])):
  sum = 0
  for j in range(len(merge_df['City'])):
    if city_count['City'][i] == merge_df['City'][j]:
      sum += merge_df['Profit'][j]
  city_count['Profit'][i] = sum

city_count


# In[51]:


plt.figure(figsize=(12, 5))
bars = plt.bar(city_count['City'], city_count['Profit'],color='#083c95')
plt.bar_label(bars)

plt.xticks(rotation=90,color = 'black')
plt.yticks(color = 'black')

plt.title('Profit by City',color='#13301f')
plt.xlabel('City',color='#13301f')
plt.ylabel('Profit',color='#13301f')
plt.show()


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




