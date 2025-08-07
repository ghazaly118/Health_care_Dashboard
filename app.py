import dash
import dash_core_components as dcc
import dash_html_components as html
import numpy as np
import pandas as pd
from dash.dependencies import Input, Output
import plotly.express as px

# External stylesheets
external_stylesheets = ['https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css']

# Load and preprocess data
data = pd.read_csv("KaggleV2-May-2016.csv")
app = dash.Dash(__name__, external_stylesheets=external_stylesheets)

# Data cleaning
data.drop(data[data["Age"] == -1].index, inplace=True)
min_age = data['Age'].min()
max_age = data['Age'].max()

# Calculate metrics
patients = data['PatientId'].nunique()
Female = data[data['Gender'] == 'F']['PatientId'].nunique()
Male = data[data['Gender'] == 'M']['PatientId'].nunique()
average_age = data.drop_duplicates(subset='PatientId')['Age'].mean()

# Date processing
data['ScheduledDay'] = pd.to_datetime(data['ScheduledDay'])
data['AppointmentDay'] = pd.to_datetime(data['AppointmentDay'])
data['WaitingDays'] = (data['AppointmentDay'].dt.date - data['ScheduledDay'].dt.date).apply(lambda x: x.days)

# App layout
app.layout = html.Div([
    #insights
    html.Div([
        html.Div([
            html.Div([
                html.I(className="bi bi-camera-reels-fill", style={"fontSize": "30px", "marginBottom": "10px"}),
                html.Div(f"{patients}", style={"fontSize": "24px", 'color': 'white', "fontWeight": "bold"}),
                html.Div("Patients", style={"fontSize": "16px", 'color': 'white', "fontWeight": "500"})
            ], className="info-box")
        ], className="col-4 col-md-3"),

        html.Div([
            html.Div([
                html.I(className="bi bi-translate", style={"fontSize": "30px", "marginBottom": "10px"}),
                html.Div(f"{Female}", style={"fontSize": "24px", 'color': 'white', "fontWeight": "bold"}),
                html.Div("Females", style={"fontSize": "16px", 'color': 'white', "fontWeight": "500"})
            ], className="info-box")
        ], className="col-4 col-md-3"),

        html.Div([
            html.Div([
                html.I(className="bi bi-globe-americas", style={"fontSize": "30px", "marginBottom": "10px"}),
                html.Div(f"{Male}", style={"fontSize": "24px", 'color': 'white', "fontWeight": "bold"}),
                html.Div("Males", style={"fontSize": "16px", 'color': 'white', "fontWeight": "500"})
            ], className="info-box")
        ], className="col-4 col-md-3"),

        html.Div([
            html.Div([
                html.I(className="bi bi-check-square-fill", style={"fontSize": "30px", "marginBottom": "10px"}),
                html.Div(f"{average_age:.0f}", style={"fontSize": "24px", 'color': 'white', "fontWeight": "bold"}),
                html.Div("Average Age", style={"fontSize": "16px", 'color': 'white', "fontWeight": "500"})
            ], className="info-box")
        ], className="col-6 col-md-3"),
    ], className="row g-4 mb-4"),

    #filters
    html.Div([
        html.Div([
            html.H4("Select Gender", className="text-white mb-2"),
            dcc.Dropdown(
                id='gender-dropdown',
                options=[
                    {'label': 'Male', 'value': 'M'},
                    {'label': 'Female', 'value': 'F'},
                ],
                value=['M', 'F'],
                multi=True,
                className='mb-4'
            )
        ], className="col-md-6"),

        html.Div([
            html.H4("Filter by Medical Conditions", className="text-white mb-2"),
            dcc.Dropdown(
                id='medical-dropdown',
                options=[
                    {'label': 'Hipertension', 'value': 'Hipertension'},
                    {'label': 'Diabetes', 'value': 'Diabetes'},
                    {'label': 'Alcoholism', 'value': 'Alcoholism'},
                    {'label': 'Handcap', 'value': 'Handcap'},
                ],
                value=['Hipertension', 'Diabetes', 'Alcoholism', 'Handcap'],
                multi=True,
                className='mb-4'
            )
        ], className="col-md-6"),
    ], className="row g-4"),

    # Age slider
    html.Div([
        html.H4("Filter by Age", className="text-white mb-3"),
        dcc.Slider(
            id='age-slider',
            min=min_age,
            max=max_age,
            step=1,
            marks={i: str(i) for i in range(int(min_age), int(max_age)+1, 10)},
            value=int((min_age + max_age) / 2),
            tooltip={"placement": "bottom"},
        )
    ], className="col-md-8 mx-auto mt-4"),

    #Attendance filter
    html.Div([
        html.Div([
            html.Label("Attendance Filter:", className="text-white fs-5 fw-semibold me-3"),
            dcc.Checklist(
                id='checkbox-choice',
                options=[
                    {'label': 'Showed Up', 'value': 'Yes'},
                    {'label': "Didn't Show Up", 'value': 'No'}
                ],
                value=['Yes', 'No'],
                labelStyle={'display': 'inline-block', 'margin-right': '20px'},
                inputStyle={"margin-right": "8px"}
            )
        ], className="d-flex align-items-center text-white flex-wrap justify-content-center gap-3")
    ], className="bg-dark p-4 rounded text-white shadow mt-4 mb-4"),

    #Scholarship filter
    html.Div([
        html.Div([
            html.Label("scholarship Filter:", className="text-white fs-5 fw-semibold me-3"),
            dcc.Checklist(
                id='Scholarship-choice',
                options=[
                    {'label': 'scholarship', 'value': 1},
                    {'label': "Not a scholarship", 'value': 0}
                ],
                value=[1, 0],
                labelStyle={'display': 'inline-block', 'margin-right': '20px'},
                inputStyle={"margin-right": "8px"}
            )
        ], className="d-flex align-items-center text-white flex-wrap justify-content-center gap-3")
    ], className="bg-dark p-4 rounded text-white shadow mt-4 mb-4"),

    html.Hr(style={
        "border": "3px solid white",
        "margin": "20px 0"
    }),

    # Visualization section
    html.Div([
        # First two graphs
        html.Div([
            html.Div([
                html.H4("Age Distribution ", className="text-white"),
                dcc.Graph(id='age-slider-a')
            ], className="col-md-6 mb-4", style={'height': '60vh', 'padding': '20px'}),

            html.Div([
                html.H4("Medical Condition", className="text-white"),
                dcc.Graph(id='medical')
            ], className="col-md-6 mb-4", style={'height': '60vh', 'padding': '20px'})
        ], className="row"),

        # neighbor hood graph
        html.Div([
            html.Div([
                html.H4("neighborhood Distribution ", className="text-white"),
                dcc.Graph(id='Neighborhood_')
            ], className="col-md-10 mx-auto mb-4", style={'height': '60vh', 'padding': '20px'}),
        ], className="row"),

        #last two graphes
        html.Div([
            html.Div([
                html.H4("Delay time for Genders", className="text-white"),
                dcc.Graph(id='histo')
            ], className="col-md-6 mb-4", style={'height': '60vh', 'padding': '20px'}),

            html.Div([
                html.H4("SMS recived", className="text-white"),
                dcc.Graph(id='sms')
            ], className="col-md-6 mb-4", style={'height': '60vh', 'padding': '20px'})
        ], className="row"),
    ])
], style={"backgroundColor": "#000", "padding": "10px"})

## callback for age histo
@app.callback(
    Output('age-slider-a', 'figure'),
    Input('gender-dropdown', 'value'),
    Input('age-slider', 'value'),
    Input('checkbox-choice', 'value'),
    Input('medical-dropdown', 'value'),
    Input('Scholarship-choice', 'value')
)
def update_left_slider_graph(selected_gender, selected_age, selected_show, Selected_medical, Scholarship):
    filtered = data[
        (data["Gender"].isin(selected_gender)) &
        (data["Age"] <= selected_age) &
        (data["No-show"].isin(selected_show)) &
        (data["Scholarship"].isin(Scholarship))
    ]

    fig = px.histogram(
        filtered,
        x='Age',
        color='Gender',
        title='Age Distribution',
        color_discrete_sequence=px.colors.qualitative.Set1,
        opacity=0.75)
    
    fig.update_layout(
        title=dict(x=0.5, font=dict(size=20)),
        xaxis_title="Age",
        yaxis_title="Patient Count",
        paper_bgcolor="#060614",
        plot_bgcolor="#1e1e2f",
        font=dict(color="white"),
        legend_title_text='Gender'
    )
    return fig
## callback for condition bar
@app.callback(
    Output('medical', 'figure'),
    Input('gender-dropdown', 'value'),
    Input('medical-dropdown', 'value'),
    Input('Scholarship-choice', 'value')
)
def update_bar_chart(selected_gender, selected_medical, Scholarship):
    filtered = data
    filtered = filtered[filtered['Gender'].isin(selected_gender) &
                          (filtered['Scholarship'].isin(Scholarship))]

    all_medical_cols = ['Hipertension', 'Diabetes', 'Alcoholism', 'Handcap']
    medical_cols = [col for col in selected_medical if col in all_medical_cols] if selected_medical else all_medical_cols

    grouped = filtered.groupby('Gender')[medical_cols].sum().reset_index()
    melted = grouped.melt(id_vars='Gender', var_name='Condition', value_name='Count')

    fig = px.bar(
        melted,
        x='Condition',
        y='Count',
        color='Gender',
        barmode='group',
        title='Medical Conditions by Gender'
    )

    fig.update_layout(
        paper_bgcolor="#060614",
        plot_bgcolor="#1e1e2f",
        font=dict(color="white"),
        legend_title_text='Gender'
    )

    return fig
## callback for neighboorhood bar
@app.callback(
    Output('Neighborhood_', 'figure'),
    Input('checkbox-choice', 'value'),
    Input('age-slider', 'value'),
)
def update_neighborhood_bar(choice, age):
    filtered = data[data['No-show'].isin(choice) & (data['Age'] <= age)]
    grouped = filtered['Neighbourhood'].value_counts().reset_index()
    grouped.columns = ['Neighbourhood', 'Count']

    fig = px.bar(
        grouped,
        x='Neighbourhood',
        y='Count',
        title='Patients Who Showed Up by Neighborhood',
        labels={'Count': 'Number of Showed-Up Patients'},
    )

    fig.update_layout(
        xaxis_tickangle=-45,
        paper_bgcolor="#060614",
        plot_bgcolor="#1e1e2f",
        font=dict(color="white")
    )

    return fig
## callback for delay bosplot
@app.callback(
    Output('histo', 'figure'),
    Input('gender-dropdown', 'value'),
  
)
def waiting_day(selected_gender):
    filtered = data[
        (data["Gender"].isin(selected_gender)) 
    ]

    fig = px.histogram(
        filtered,
        x='WaitingDays',
        color='Gender',
        title='Delay Distribution',
        color_discrete_sequence=px.colors.qualitative.Set1,
        opacity=0.75)
    
    fig.update_layout(
        title=dict(x=0.5, font=dict(size=20)),
        xaxis_title="Delay",
        yaxis_title="Patient Count",
        paper_bgcolor="#060614",
        plot_bgcolor="#1e1e2f",
        font=dict(color="white"),
        legend_title_text='Gender',
        xaxis_range=[0, 60]
    )
    return fig
## callback for sms pie
@app.callback(
    Output('sms', 'figure'),
    Input('checkbox-choice', 'value')  
)
def sms_pie(selected_noshow):
  
    sms_show = pd.crosstab(data['SMS_received'], data['No-show'])
    

    sms_show = sms_show.rename(columns={'No': 'Showed Up', 'Yes': 'No Show'})
    sms_show.index = sms_show.index.map({0: 'No SMS', 1: 'Received SMS'})
    

    sms_show = sms_show.stack().reset_index()
    sms_show.columns = ['SMS Status', 'Attendance', 'Count']
    
  
    fig = px.pie(
        sms_show,
        values='Count',
        names=sms_show['SMS Status'] + ' - ' + sms_show['Attendance'],
        title='Appointment Attendance by SMS Notification Status',
        hole=0.3, 
        color_discrete_sequence=px.colors.qualitative.Dark2
    )
    
    fig.update_layout(
        paper_bgcolor="#060614",
        plot_bgcolor="#1e1e2f",
        font_color="white",
        legend_title_text="SMS & Attendance",
        title_x=0.5
    )
    fig.update_traces(
        textposition='inside',
        textinfo='percent',
        insidetextorientation='radial'
    )
    
    return fig
if __name__ == '__main__':
    app.run(debug=True, port=8050)