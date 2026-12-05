import plotly as pl 
import pandas as pd
import sqlalchemy as sa
import plotly.express as px
import plotly.graph_objects as go
from sqlalchemy.engine import create_engine
#connecting to the HPlusSupport database
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

connection_url = URL.create(
    "mysql+pymysql",
    username="root",
    password="pass@123",
    host="localhost",
    port=3306,
    database="hplussport"
)

engine = create_engine(connection_url)



# Load table into DataFrame
df = pd.read_sql_query("SELECT * FROM v_orders", engine)

'''print(df.head())
TO CREATE A BAR GRAPH USING PLOTLY EXPRESS for the Total Due column against the OrderDate column
fig = px.bar(df, x='OrderDate', y='Total Due')
fig.show()'''
import dash
from dash import dcc
from dash import html

fig = go.Figure()

for index, row in df.iterrows():
    df_salesperson = df[df['Salesperson'] == row.Salesperson]
    fig.add_trace(
        go.Scatter(x=list(df_salesperson.OrderDate),
               y=list(df_salesperson['Total Due']),
               name=row.Salesperson,
               text=list(df['Total Due'].round(1)),
               textposition="top left"))

salesperson_list = []
visibility = [False for i in range(len(df['Salesperson']))]
for index, row in df.iterrows():
    visibility = [False for i in range(len(df['Salesperson']))]
    visibility[index] = True
    d = dict(label=row.Salesperson,
          method="update",
        args=[{"visible": visibility},
               {"title": "Order Summary",
                "annotations": []}])

    salesperson_list.append(d)
    

fig.update_layout(
    updatemenus=[
        dict(
            active=0,
            buttons=salesperson_list,
        )
    ])
app = dash.Dash()
app.layout = html.Div([
    dcc.Graph(figure=fig)
])

app.run(debug=True, use_reloader=False)