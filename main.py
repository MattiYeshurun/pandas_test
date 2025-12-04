from utils import *

df = load_json()
replacing_existing_columns(df)
clear_html(df)
replace_value(df)
create_month(df)
create_high_value_order(df)
avg_ratint(df)
filter_in_amount(df)
create_delivery_status(df)
save_to_file(df)



