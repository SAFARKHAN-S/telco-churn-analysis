import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from db_config import DB_CONFIG

cfg = DB_CONFIG
password_encoded = quote_plus(cfg['password'])
engine = create_engine (
    f"postgresql://{cfg['user']}:{password_encoded}@"
    f"{cfg['host']}:{cfg['port']}/{cfg['database']}"
)

df = pd.read_sql("SELECT * FROM telecom_churn",engine)
print(df.shape)
df.head()
