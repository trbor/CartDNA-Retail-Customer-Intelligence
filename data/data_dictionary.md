# Data Dictionary — QVI Retail Analytics

## File 1: QVI_transaction_data.xlsx
| Column | Type | Description |
|---|---|---|
| DATE | int (Excel serial) | Transaction date |
| STORE_NBR | int | Unique store identifier |
| LYLTY_CARD_NBR | int | Customer loyalty card number |
| TXN_ID | int | Unique transaction ID |
| PROD_NBR | int | Product number |
| PROD_NAME | str | Full product name (brand + size) |
| PROD_QTY | int | Quantity purchased |
| TOT_SALES | float | Total sales amount (AUD) |

## File 2: QVI_purchase_behaviour.csv
| Column | Type | Description |
|---|---|---|
| LYLTY_CARD_NBR | int | Customer loyalty card (join key) |
| LIFESTAGE | str | Customer life stage segment |
| PREMIUM_CUSTOMER | str | Customer tier (Premium/Mainstream/Budget) |

## Lifestage Values
- YOUNG SINGLES/COUPLES
- YOUNG FAMILIES
- MIDAGE SINGLES/COUPLES
- NEW FAMILIES
- OLDER SINGLES/COUPLES
- OLDER FAMILIES
- RETIREES

## Premium Customer Values
- Premium
- Mainstream
- Budget
