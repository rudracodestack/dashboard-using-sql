#Import the libraries needed to run the code
import pandas as pd
import sqlalchemy as sa
import plotly.express as px
import plotly.graph_objects as go
from sqlalchemy.engine import URL, create_engine
# Connecting to the HPlusSport database

connection_url = URL.create(
    "mysql+pymysql",
    username="root",
    password="pass@123",
    host="localhost",
    port=3306,
    database="hplussport"
)

engine = create_engine(connection_url)

connection = engine.connect()
#Let's take a peak at our data. This code shows the first 5 records
df = pd.read_sql_query("SELECT * FROM V_CustomerOrderSummary",
                       connection)
print(df.head())
#Now we'll make a simple bar chart of sales by year
fig = px.bar(df, x='State', y='Total_Sales')
fig.show()


# Create a Web-based Dashboard using Dash
import dash
from dash import dcc
from dash import html

fig = go.Figure()

fig.add_trace(
    go.Bar(x=list(df.State),
        y=list(df.Total_Sales),
        name='Total Sales',
        text=list(df.Total_Sales.round(1)),
           textposition="auto"))

fig.add_trace(
    go.Bar(x=list(df.State),
           y=list(df.Avg_Due),
           name='Average Sales',
           text=list(df.Avg_Due.round(1)),
           textposition="auto"))

fig.add_trace(
    go.Bar(x=list(df.State),
           y=list(df.Min_Due),
           name='Min Sales',
           text=list(df.Min_Due.round(1)),
           textposition="auto"))

fig.add_trace(
    go.Bar(x=list(df.State),
           y=list(df.Max_Due),
           name='Max Sales',
           text=list(df.Max_Due.round(1)),
           textposition="auto"))

label_list = [
    dict(label='Total Sales',
          method="update",
        args=[{"visible": [True, False, False, False]},
               {"title": "H Plus Sport Order Summary",
                "annotations": []}]),
    dict(label='Average Sales',
         method="update",
         args=[{"visible": [False, True, False, False]},
               {"title": "H Plus Sport Order Summary",
               "annotations": []}]),
    dict(label='Min Sales',
          method="update",
        args=[{"visible": [False, False, True, False]},
               {"title": "H Plus Sport Order Summary",
                "annotations": []}]),
    dict(label='Max Sales',
         method="update",
         args=[{"visible": [False, False, False, True]},
               {"title": "H Plus Sport Order Summary",
               "annotations": []}])
]
    
fig.update_layout(
    updatemenus=[
        dict(
            active=0,
            buttons=label_list,
        )
    ])
app = dash.Dash()
app.layout = html.Div([
    dcc.Graph(figure=fig)
])

app.run(debug=True, use_reloader=False)