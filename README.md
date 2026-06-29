Data Cleaning Summary Report:-

Column Standardization: All column headers were converted to lowercase and spaces were replaced with underscores to ensure uniform formatting.

Missing Values: Checked for null values using .isnull(). Numeric missing values were imputed using the column median, and categorical missing values were filled with the string "Unknown" (or rows were dropped).

Duplicates Removed: Checked for identical records and removed duplicate rows using .drop_duplicates().

Text Standardization: All categorical/text columns were stripped of leading/trailing whitespace and standardized using Title Case for consistency.

Date Formatting: Date strings were cast to the standard pandas datetime format.

Data Type Corrections: Ensured logical data types (e.g., casting float representations of age into integers).
