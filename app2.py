from flask import Flask, render_template, request, redirect
import sqlite3



app = Flask(__name__)

# Function to connect to the database
def get_db_connection():
    conn = sqlite3.connect('Utstyr.db')
    conn.row_factory = sqlite3.Row
    return conn

# Route for the home page
@app.route('/')
def index():
    conn = get_db_connection()
    varer = conn.execute('SELECT * FROM inventar').fetchall()
    conn.close()
    return render_template('index.html', varer=varer)

# Route for adding new items

@app.route('/leggtil', methods=('GET', 'POST'))
def leggtil():
    if request.method == 'POST':
        navn = request.form.get('navn', '').strip()
        antall_raw = request.form.get('antall', '').strip()
        tilstand = request.form.get('tilstand', 'Tilgjengelig').strip()
        lånt_av = request.form.get('lånt_av', '').strip()
        dato_utlånt = request.form.get('dato_utlånt', '').strip()
        pris = request.form.get('pris')          
        beskrivelse = request.form.get('beskrivelse', '')  

        try:
            antall = int(antall_raw) if antall_raw != '' else 0
        except ValueError:
            antall = 0

        conn = get_db_connection()
        try:
            
            conn.execute(
                'INSERT INTO inventar (navn, pris, antall, beskrivelse, tilstand, lånt_av, dato_utlånt) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (navn, pris, antall, beskrivelse, tilstand, lånt_av, dato_utlånt)
            )
            conn.commit()
        except Exception as e:
            conn.rollback()
            print("ERROR inserting item:", e)   # look at your terminal for the real error
            conn.close()
            return f"Error saving item: {e}", 500
        conn.close()
        return redirect('/')

    return render_template('leggtil.html')



# Route for registering loan/return
@app.route('/skjema', methods=('GET', 'POST'))
def skjema():
    conn = get_db_connection()
    varer = conn.execute('SELECT id, navn, tilstand, lånt_av, dato_utlånt FROM inventar').fetchall()

    if request.method == 'POST':
        vare_id = request.form['vare_id']
        handling = request.form['handling']
        antall = request.form.get('antall', '0')
        lånt_av = request.form.get('lånt_av', '')
        dato = request.form.get('dato_utlånt', '')  
         
        if handling == 'utlån':
            conn.execute(
                'UPDATE inventar SET antall = ?,lånt_av = ?, dato_utlånt = ?, tilstand = ? WHERE id = ?',
                (antall,lånt_av, dato,'Reservert', vare_id,)
            )
        else:  # innlevering
            conn.execute(
                'UPDATE inventar SET antall = ?,lånt_av = ?, dato_utlånt = ?, tilstand = ? WHERE id = ?',
                ('1','', '','Tilgjengelig', vare_id)
            )
        
        conn.commit()
        conn.close()  
        # Handle form submission logic here
        return redirect('/')
    
    conn.close()
    return render_template('skjema.html', varer=varer)



if __name__ == '__main__':
    app.run(debug=True)



