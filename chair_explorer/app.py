from flask import Flask, jsonify, render_template, abort
from pathlib import Path
import json, pandas as pd
app = Flask(__name__)
DATA = Path(__file__).parent / 'data'
manifest = json.loads((DATA/'mesh_manifest.json').read_text())
summary = pd.read_csv(DATA/'mesh_summary.csv').set_index('model_id')
furniture = pd.read_csv(DATA/'furniture_cleaned.csv')
@app.get('/')
def home(): return render_template('index.html')
@app.get('/api/meshes')
def meshes():
    return jsonify([{**m, **json.loads(summary.loc[m['model_id']].to_json())} for m in manifest])
@app.get('/api/mesh/<model_id>')
def mesh(model_id):
    m = next((m for m in manifest if m['model_id']==model_id), None)
    if m is None: abort(404)
    return jsonify(json.loads((DATA/m['geometry']).read_text()))
@app.get('/api/furniture')
def records(): return app.response_class(furniture.to_json(orient='records'), mimetype='application/json')
if __name__ == '__main__': app.run(host='0.0.0.0',port=5000,debug=False)
