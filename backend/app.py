from flask import Flask, request, make_response, jsonify, render_template
from pony import orm

DB = orm.Database()

app = Flask(__name__, template_folder='../frontend/templates',
            static_folder='../frontend/static')


class Tim(DB.Entity):
    id      = orm.PrimaryKey(int, auto=True)
    naziv   = orm.Required(str, unique=True)
    grad    = orm.Required(str)
    domace_utakmice    = orm.Set('Utakmica', reverse='tim_domacin')
    gostujuce_utakmice = orm.Set('Utakmica', reverse='tim_gost')


class Utakmica(DB.Entity):
    id          = orm.PrimaryKey(int, auto=False)
    tim_domacin = orm.Required(Tim, reverse='domace_utakmice')
    tim_gost    = orm.Required(Tim, reverse='gostujuce_utakmice')
    golovi_dom  = orm.Required(int, default=0)
    golovi_gost = orm.Required(int, default=0)
    bodovi_dom  = orm.Required(int, default=0)
    bodovi_gost = orm.Required(int, default=0)
    kolo        = orm.Required(int)


DB.bind(provider='sqlite', filename='hnl.sqlite', create_db=True)
DB.generate_mapping(create_tables=True)

HNL_TIMOVI = [
    ('Dinamo',        'Zagreb'),
    ('Hajduk',        'Split'),
    ('Rijeka',        'Rijeka'),
    ('Osijek',        'Osijek'),
    ('Istra',         'Pula'),
    ('Varaždin',      'Varaždin'),
    ('Lokomotiva',    'Zagreb'),
    ('Slaven Belupo', 'Koprivnica'),
    ('Rudeš',         'Zagreb'),
    ('Gorica',        'Zagreb'),
]

with orm.db_session:
    if orm.count(t for t in Tim) == 0:
        for naziv, grad in HNL_TIMOVI:
            Tim(naziv=naziv, grad=grad)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/utakmice-stranica')
def utakmice_stranica():
    return render_template('utakmice.html')

@app.route('/ljestvica-stranica')
def ljestvica_stranica():
    return render_template('ljestvica.html')


@app.route('/timovi', methods=['GET'])
def timovi():
    try:
        with orm.db_session:
            lista = [{'id': t.id, 'naziv': t.naziv, 'grad': t.grad}
                     for t in orm.select(t for t in Tim)]
        return make_response(jsonify({'response': 'Success', 'timovi': lista}), 200)
    except Exception as e:
        return make_response(jsonify({'response': 'Fail', 'error': str(e), 'timovi': []}), 400)


@app.route('/utakmice', methods=['GET', 'POST'])
def utakmice():
    if request.method == 'POST':
        data = request.get_json(force=True, silent=True)
        if not data:
            return make_response(jsonify({'response': 'Fail', 'error': 'Nema JSON podataka'}), 400)
        try:
            with orm.db_session:
                uid  = int(data['id'])
                dom  = Tim[int(data['tim_domacin_id'])]
                gost = Tim[int(data['tim_gost_id'])]
                gd   = int(data.get('golovi_dom', 0))
                gg   = int(data.get('golovi_gost', 0))
                kolo = int(data['kolo'])
                if gd > gg:    bd, bg = 3, 0
                elif gd == gg: bd, bg = 1, 1
                else:          bd, bg = 0, 3
                Utakmica(id=uid, tim_domacin=dom, tim_gost=gost,
                         golovi_dom=gd, golovi_gost=gg,
                         bodovi_dom=bd, bodovi_gost=bg, kolo=kolo)
            return make_response(jsonify({'response': 'Success'}), 201)
        except Exception as e:
            if 'UNIQUE constraint failed: Utakmica.id' in str(e):
                return make_response(jsonify({'response': 'Fail', 'error': 'Utakmica s tim ID-om već postoji! Odaberite drugi ID.'}), 400)
            return make_response(jsonify({'response': 'Fail', 'error': str(e)}), 400)
    else:
        try:
            with orm.db_session:
                kolo = request.args.get('kolo')
                if kolo:
                    lista = [_u_dict(u) for u in orm.select(u for u in Utakmica if u.kolo == int(kolo))]
                else:
                    lista = [_u_dict(u) for u in orm.select(u for u in Utakmica).order_by(Utakmica.kolo)]
            return make_response(jsonify({'response': 'Success', 'utakmice': lista}), 200)
        except Exception as e:
            return make_response(jsonify({'response': 'Fail', 'error': str(e), 'utakmice': []}), 400)


@app.route('/utakmice/<int:uid>', methods=['DELETE'])
def obrisi_utakmicu(uid):
    try:
        with orm.db_session:
            Utakmica[uid].delete()
        return make_response(jsonify({'response': 'Success'}), 200)
    except orm.ObjectNotFound:
        return make_response(jsonify({'response': 'Fail', 'error': f'Utakmica {uid} nije pronađena'}), 404)
    except Exception as e:
        return make_response(jsonify({'response': 'Fail', 'error': str(e)}), 400)


@app.route('/utakmice/<int:uid>/rezultat', methods=['PATCH'])
def izmjeni_rezultat(uid):
    data = request.get_json(force=True, silent=True) or {}
    try:
        with orm.db_session:
            u = Utakmica[uid]
            if 'golovi_dom'  in data: u.golovi_dom  = int(data['golovi_dom'])
            if 'golovi_gost' in data: u.golovi_gost = int(data['golovi_gost'])
            if u.golovi_dom > u.golovi_gost:    u.bodovi_dom, u.bodovi_gost = 3, 0
            elif u.golovi_dom == u.golovi_gost:  u.bodovi_dom, u.bodovi_gost = 1, 1
            else:                                u.bodovi_dom, u.bodovi_gost = 0, 3
            result = _u_dict(u)
        return make_response(jsonify({'response': 'Success', 'utakmica': result}), 200)
    except orm.ObjectNotFound:
        return make_response(jsonify({'response': 'Fail', 'error': f'Utakmica {uid} nije pronađena'}), 404)
    except Exception as e:
        return make_response(jsonify({'response': 'Fail', 'error': str(e)}), 400)


def _u_dict(u):
    return {
        'id': u.id, 'kolo': u.kolo,
        'tim_domacin_id': u.tim_domacin.id, 'tim_domacin': u.tim_domacin.naziv,
        'tim_gost_id':    u.tim_gost.id,    'tim_gost':    u.tim_gost.naziv,
        'golovi_dom': u.golovi_dom, 'golovi_gost': u.golovi_gost,
        'bodovi_dom': u.bodovi_dom, 'bodovi_gost': u.bodovi_gost,
    }


@app.route('/ljestvica', methods=['GET'])
def ljestvica():
    try:
        with orm.db_session:
            rezultat = []
            for t in orm.select(t for t in Tim):
                o = p = r = po = gd = gp = b = 0
                for u in t.domace_utakmice:
                    o += 1; gd += u.golovi_dom; gp += u.golovi_gost; b += u.bodovi_dom
                    if u.golovi_dom > u.golovi_gost: p += 1
                    elif u.golovi_dom == u.golovi_gost: r += 1
                    else: po += 1
                for u in t.gostujuce_utakmice:
                    o += 1; gd += u.golovi_gost; gp += u.golovi_dom; b += u.bodovi_gost
                    if u.golovi_gost > u.golovi_dom: p += 1
                    elif u.golovi_gost == u.golovi_dom: r += 1
                    else: po += 1
                rezultat.append({'id': t.id, 'naziv': t.naziv, 'grad': t.grad,
                    'odigrano': o, 'pobjede': p, 'remiji': r, 'porazi': po,
                    'dani': gd, 'primljeni': gp, 'razlika': gd - gp, 'bodovi': b})
        rezultat.sort(key=lambda x: (x['bodovi'], x['razlika'], x['dani']), reverse=True)
        return make_response(jsonify({'response': 'Success', 'ljestvica': rezultat}), 200)
    except Exception as e:
        return make_response(jsonify({'response': 'Fail', 'error': str(e)}), 400)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
