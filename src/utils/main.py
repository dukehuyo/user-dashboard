import dash
import dash_core_components as dcc
import dash_html_components as html
from dash.dependencies import Input, Output

app = dash.Dash(__name__, external_stylesheets=['bulma/css/bulma.css'])

app.layout = html.Div([
    html.H1('User Dashboard'),
    html.Div([
        html.Div([
            html.H2('User Information'),
            html.Div([
                html.P('Name: John Doe'),
                html.P('Email: johndoe@example.com'),
                html.P('Username: johndoe')
            ], className='columns')
        ], className='column is-half'),
        html.Div([
            html.H2('User Stats'),
            html.Div([
                html.P('Total Messages: 100'),
                html.P('Active Status: Online')
            ], className='columns')
        ], className='column is-half')
    ], className='columns')
])

if __name__ == '__main__':
    app.run_server(debug=True)