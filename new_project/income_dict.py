# Turn the DataFrame into a dictionary, using 'IncomeID' as the main key
# This helps us find, edit or delete income entries by their ID
from income import income_df


income_dict = income_df.set_index("IncomeID").to_dict("index")