#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pyodbc


# In[2]:


conn = pyodbc.connect(
    "Driver={SQL Server Native Client 11.0};"
    "Server=DESKTOP-O238657\SQLEXPRESS;"
    "Database=MY_WORK;"
    "Trusted_Connection=yes;"
)


# In[3]:


conn


# In[5]:


conn.getinfo


# In[30]:


def read(conn):
    print("Read")
    cursor = conn.cursor()
    cursor.execute("select * from TIPS")       
    return cursor

def create(conn):
    print("Create")
    cursor = conn.cursor()
    cursor.execute("Insert into TIPS(BILL_AMT,TIP_AMT,SEX,SMOKER,DAY_OF_THE_WEEK,TIME_OF_THE_DAY,NUMBER_OF_GUESTS) VALUES(?,?,?,?,?,?,?);",
                  (100,20,'M','No','Mon','Lunch',5))
    conn.commit()
    read(conn)


# In[32]:


df = list(read(conn))


# In[33]:


print(df)


# In[31]:


create(conn)


# In[ ]:




