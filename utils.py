import pandas as pd

#Answers to the Pandas test

#step 0

def load_json():
    df = pd.read_json('orders_simple.json')
    return df

#step 1
#This function loads a JSON file and reads the data and displays it in a DATAFRAME.
def replacing_existing_columns(df):
    df["total_amount"] = df["total_amount"].str.replace("$", "").astype(float)
    df["shipping_days"] = df["shipping_days"].astype(int)
    df["customer_age"] = df["customer_age"].astype(int)
    df["rating"] = df["rating"].astype(float)
    df["order_date"] = pd.to_datetime(df["order_date"])
    return df

#step2
def clear_html(df):
    df['items_html'] = df['items_html'].str.replace('<b>|</b>|<br>|</br>', ' ', regex=True)
    return df

#step3
def replace_value(df):
    df['coupon_used'] = df['coupon_used'].str.replace("^\s*$", "no coupon", regex=True)
    return df

#step 4
def create_month(df):
    df["order_month"] = pd.to_datetime(df["order_date"]).dt.month
    return df

#step5
def create_high_value_order(df):
    df["high_value_order"] = df["total_amount"] > df["total_amount"].mean()
    df["total_amount"].sort_values(ascending=False)
    return df

#step6
def avg_ratint(df):
    df["avg_rating_per_country"] = df.groupby("country")["rating"].transform("mean")
    return df

#step7
def filter_in_amount(df):
    df = df.loc[(df["total_amount"] > 1000) & (df["rating"] > 4.5)]
    return df

#step8
def create_delivery_status(df):
    df["delivery_status"] = "on_time"
    df.loc[df["shipping_days"] > 7, "delivery_status"] = "delayed"
    return df

#step9
def save_to_file(df):
    df.to_csv("clean_orders_[ID_NUMBER].csv")
    return df

