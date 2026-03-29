from flask import Flask, render_template, request, redirect, url_for, session, send_file, flash
import mysql.connector
import base64, os, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import os
import random
from datetime import date
from flask import Flask, request, session, flash, render_template, redirect, url_for
import mysql.connector
from ultralytics import YOLO
from datetime import datetime
app = Flask(__name__)
app.secret_key = 'a'
model = YOLO('runs/detect/cardam/weights/best.pt')

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/AdminLogin')
def AdminLogin():
    return render_template('AdminLogin.html')


@app.route('/OfficerLogin')
def OfficerLogin():
    return render_template('OfficerLogin.html')


@app.route('/UserLogin')
def UserLogin():
    return render_template('UserLogin.html')


@app.route('/NewOfficer')
def NewOfficer():
    return render_template('NewOfficer.html')


@app.route('/NewUser')
def NewUser():
    return render_template('NewUser.html')


@app.route("/adminlogin", methods=['GET', 'POST'])
def adminlogin():
    if request.method == 'POST':
        if request.form['uname'] == 'admin' and request.form['password'] == 'admin':

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM officertb ")
            data = cur.fetchall()

            return render_template('AdminHome.html', data=data)

        else:
            flash('Username or Password is wrong')
            return render_template('AdminLogin.html')


@app.route("/AdminHome")
def AdminHome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM officertb ")
    data = cur.fetchall()

    return render_template('AdminHome.html', data=data)


@app.route("/AUserInfo")
def AUserInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb ")
    data = cur.fetchall()
    return render_template('AUserInfo.html', data=data)


@app.route('/SFileInfo')
def SFileInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM filetb ")
    data1 = cur.fetchall()
    return render_template('SFileInfo.html', data=data1)


@app.route('/AActivityInfo')
def AActivityInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM filetb ")
    data1 = cur.fetchall()
    return render_template('AActivityInfo.html', data=data1)


@app.route("/newofficer", methods=['GET', 'POST'])
def newofficer():
    if request.method == 'POST':
        uname = request.form['uname']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['address']
        username = request.form['username']
        password = request.form['password']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from officertb where username='" + username + "'  ")
        data = cursor.fetchone()
        if data is None:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO officertb VALUES ('','" + uname + "','" + mobile + "','" + email + "','" + address + "','" + username + "','" + password + "')")
            conn.commit()
            conn.close()

            flash('Record Saved!')
            return render_template('NewOfficer.html')
        else:
            flash('Already Register This  Officer Name!')
            return render_template('NewOwner.html')


@app.route("/officerlogin", methods=['GET', 'POST'])
def officerlogin():
    if request.method == 'POST':

        username = request.form['uname']
        password = request.form['password']
        session['oname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from officertb where username='" + username + "' and Password='" + password + "' ")
        data = cursor.fetchone()
        if data is None:

            flash('Username or Password is wrong')
            return render_template('OfficerLogin.html')

        else:
            conn = mysql.connector.connect(user='root', password='', host='localhost',
                                           database='26cardamagedb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM officertb where username='" + session['oname'] + "'")
            data1 = cur.fetchall()
            return render_template('OfficerHome.html', data=data1)


@app.route('/OfficerHome')
def OfficerHome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM officertb where username='" + session['oname'] + "'")
    data1 = cur.fetchall()
    return render_template('OfficerHome.html', data=data1)


@app.route('/OUserInfo')
def OUserInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb ")
    data = cur.fetchall()


    return render_template('OUserInfo.html', data=data)


@app.route('/OActivityInfo')
def OActivityInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM filetb where Status='Pending' ")
    data = cur.fetchall()

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM filetb where Status!='Pending' ")
    data1 = cur.fetchall()
    return render_template('OActivityInfo.html', data=data,data1=data1)



@app.route("/Approved")
def Approved():
    id = request.args.get('lid')
    uname = request.args.get('uname')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cursor = conn.cursor()
    cursor.execute("SELECT  *  FROM  regtb where  username='" + uname + "'")
    data = cursor.fetchone()
    if data:
        email = data[3]


    message = "Your Insurance Approved..!"

    sendmail(email, message)

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cursor = conn.cursor()
    cursor.execute("Update filetb set Status='Approved' where id='" + id + "' ")
    conn.commit()
    conn.close()



    return OActivityInfo()


@app.route("/Reject")
def Reject():
    id = request.args.get('lid')
    uname = request.args.get('uname')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cursor = conn.cursor()
    cursor.execute("SELECT  *  FROM  regtb where  username='" + uname + "'")
    data = cursor.fetchone()
    if data:
        email = data[3]
    message = "Your Insurance  Rejected"
    sendmail(email, message)

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cursor = conn.cursor()
    cursor.execute("Update filetb set Status='Reject' where id='" + id + "' ")
    conn.commit()
    conn.close()


    return OActivityInfo()





@app.route("/newuser", methods=['GET', 'POST'])
def newuser():
    if request.method == 'POST':
        uname = request.form['uname']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['address']
        username = request.form['username']
        password = request.form['password']



        conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from regtb where username='" + username + "'  ")
        data = cursor.fetchone()
        if data is None:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO regtb VALUES ('','" + uname + "','" + mobile + "','" + email + "','" + address + "','" +
                username + "','" + password + "')")
            conn.commit()
            conn.close()

            flash('Record Saved!')


            return render_template('NewUser.html')
        else:
            flash('Already Register This  UserName!')
            return render_template('NewUser.html')




@app.route("/Download")
def Download():
    fid = request.args.get('lid')

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cursor = conn.cursor()
    cursor.execute("SELECT  *  FROM  filetb where  id='" + fid + "'")
    data = cursor.fetchone()
    if data:

        fname = data[6]

    else:
        return 'Incorrect username / password !'

    filepath = "./static/upload/" + fname

    return send_file(filepath, as_attachment=True)


@app.route("/userlogin", methods=['GET', 'POST'])
def userlogin():
    if request.method == 'POST':

        username = request.form['uname']
        password = request.form['password']

        session['uname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from regtb where username='" + username + "' and Password='" + password + "' ")
        data = cursor.fetchone()
        if data is None:

            flash('Username or Password is wrong')
            return render_template('UserLogin.html')

        else:
            flash('Login..!')
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb where username='" + session['uname'] + "'")
            data1 = cur.fetchall()
            return render_template('UserHome.html', data=data1)






@app.route('/UserHome')
def UserHome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where username='" + session['uname'] + "'")
    data1 = cur.fetchall()
    return render_template('UserHome.html', data=data1)


@app.route('/UploadFile')
def UploadFile():
    oname = session['uname']
    return render_template('UploadFile.html', uname=oname)


PART_COST = {
    'Bonnet': 8000,
    'Bumper': 5000,
    'Dickey': 7000,
    'Door': 9000,
    'Fender': 6000,
    'Light': 3500,
    'Windshield': 12000,
}

UPLOAD_FOLDER = "static/upload/"
REPORT_FOLDER = "static/reports/"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)
PREDICT_FOLDER = "static/predicted/"
os.makedirs(PREDICT_FOLDER, exist_ok=True)

def save_file(file_obj):
    prefix = random.randint(1000, 9999)
    filename = str(prefix) + "_" + file_obj.filename
    file_obj.save(os.path.join(UPLOAD_FOLDER, filename))
    return filename


def predict_damage(image_path):
    results = model.predict(source=image_path, conf=0.4)
    detected = []
    for r in results:
        for cls_id in r.boxes.cls.tolist():
            detected.append(model.names[int(cls_id)])
            filename = os.path.basename(image_path)
            save_path = os.path.join(PREDICT_FOLDER, filename)

            r.save(filename=save_path)  # 🔥 important
    return detected


def estimate_amount(detected_parts):
    if not detected_parts:
        return 1500
    total, seen = 0, set()
    for part in detected_parts:
        if part in PART_COST and part not in seen:
            total += PART_COST[part]
            seen.add(part)
    return total if total > 0 else 1500


# ────────────────────────────────────────────────────────────
# PDF GENERATOR
# ────────────────────────────────────────────────────────────

def generate_claim_pdf(claim_id, user_name, info, detected_parts,
                       amount, claim_date,
                       front_img, back_img, left_img, right_img):
    prefix = random.randint(1000, 9999)
    pdf_name = str(prefix)+".pdf"
    pdf_path = os.path.join(REPORT_FOLDER, pdf_name)

    doc = SimpleDocTemplate(
        pdf_path, pagesize=A4,
        rightMargin=20 * mm, leftMargin=20 * mm,
        topMargin=18 * mm, bottomMargin=18 * mm,
    )

    # Color palette
    RED = colors.HexColor('#E24B4A')
    DARK = colors.HexColor('#1a1a1a')
    GRAY = colors.HexColor('#6b6b6b')
    LGRAY = colors.HexColor('#f6f5f2')
    WHITE = colors.white
    BORDER = colors.HexColor('#e2e2e2')

    # Paragraph styles
    def ps(name, **kw):
        return ParagraphStyle(name, **kw)

    s_section = ps('sec', fontName='Helvetica-Bold', fontSize=10,
                   textColor=RED, spaceBefore=14, spaceAfter=6)
    s_body = ps('body', fontName='Helvetica', fontSize=9.5,
                textColor=DARK, leading=14)
    s_footer = ps('foot', fontName='Helvetica', fontSize=8,
                  textColor=GRAY, alignment=TA_CENTER)

    story = []

    # ── HEADER ──────────────────────────────────────────────
    hdr = [[
        Paragraph(
            "<font size=20><b>CAR DAMAGE</b></font><br/>"
            "<font size=11>INSURANCE CLAIM REPORT</font>",
            ps('ht', fontName='Helvetica-Bold', textColor=WHITE, leading=24)),
        Paragraph(
            f"Claim No: <b>CLM-{claim_id:04d}</b><br/>"
            f"Date: <b>{claim_date}</b><br/>"
            f"Status: <b>Pending Review</b>",
            ps('hr', fontName='Helvetica', fontSize=9,
               textColor=WHITE, leading=15, alignment=TA_RIGHT)),
    ]]
    t = Table(hdr, colWidths=[95 * mm, 75 * mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), RED),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 14),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 14),
        ('LEFTPADDING', (0, 0), (0, 0), 16),
        ('RIGHTPADDING', (-1, 0), (-1, 0), 16),
    ]))
    story += [t, Spacer(1, 14)]

    # ── CLAIMANT DETAILS ────────────────────────────────────
    story.append(Paragraph("CLAIMANT DETAILS", s_section))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
    story.append(Spacer(1, 6))

    rows = [
        ["Claimant Name", user_name],
        ["Claim Date", str(claim_date)],
        ["Incident Info", info],
    ]
    t = Table(rows, colWidths=[45 * mm, 125 * mm])
    t.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9.5),
        ('TEXTCOLOR', (0, 0), (0, -1), GRAY),
        ('TEXTCOLOR', (1, 0), (1, -1), DARK),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 0), (-1, -1), [WHITE, LGRAY]),
        ('BOX', (0, 0), (-1, -1), 0.5, BORDER),
        ('INNERGRID', (0, 0), (-1, -1), 0.3, BORDER),
    ]))
    story += [t, Spacer(1, 12)]

    # ── YOLO DETECTION TABLE ────────────────────────────────
    story.append(Paragraph("AI DAMAGE DETECTION  —  YOLO MODEL RESULTS", s_section))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
    story.append(Spacer(1, 6))

    # Header row
    def wh(txt):
        return Paragraph(f"<b>{txt}</b>",
                         ps('wh', fontName='Helvetica-Bold', fontSize=9, textColor=WHITE))

    det_rows = [[wh("Damaged Part"), wh("Repair Cost (INR)"), wh("Detected In")]]

    # Per-part view detection (re-use already-saved paths)
    view_map = [
        ('Front', os.path.join(UPLOAD_FOLDER, front_img)),
        ('Back', os.path.join(UPLOAD_FOLDER, back_img)),
        ('Left', os.path.join(UPLOAD_FOLDER, left_img)),
        ('Right', os.path.join(UPLOAD_FOLDER, right_img)),
    ]
    seen_parts = {}
    for part in detected_parts:
        if part not in seen_parts:
            views = []
            for vname, vpath in view_map:
                if part in predict_damage(vpath):
                    views.append(vname)
            seen_parts[part] = ', '.join(views) if views else 'N/A'

    if seen_parts:
        for part, views in seen_parts.items():
            det_rows.append([part, f"Rs. {PART_COST.get(part, 0):,}", views])
    else:
        det_rows.append(["No damage detected", "Rs. 1,500 (inspection fee)", "—"])

    t = Table(det_rows, colWidths=[65 * mm, 50 * mm, 55 * mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), RED),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 1), (-1, -1), DARK),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LGRAY]),
        ('BOX', (0, 0), (-1, -1), 0.5, BORDER),
        ('INNERGRID', (0, 0), (-1, -1), 0.3, BORDER),
    ]))
    story += [t, Spacer(1, 12)]

    # ── UPLOADED FILES ──────────────────────────────────────
    story.append(Paragraph("UPLOADED EVIDENCE FILES", s_section))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
    story.append(Spacer(1, 6))

    def bh(txt):
        return Paragraph(f"<b>{txt}</b>",
                         ps('bh', fontName='Helvetica-Bold', fontSize=9, textColor=WHITE))

    img_rows = [
        [bh("View"), bh("Filename")],
        ["Front", front_img],
        ["Back", back_img],
        ["Left", left_img],
        ["Right", right_img],
        ["FIR", "See uploaded FIR file"],
    ]
    t = Table(img_rows, colWidths=[35 * mm, 135 * mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), DARK),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 1), (-1, -1), DARK),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LGRAY]),
        ('BOX', (0, 0), (-1, -1), 0.5, BORDER),
        ('INNERGRID', (0, 0), (-1, -1), 0.3, BORDER),
    ]))
    story += [t, Spacer(1, 14)]

    # ── TOTAL AMOUNT BOX ────────────────────────────────────
    amt_row = [[
        Paragraph("ESTIMATED CLAIM AMOUNT",
                  ps('al', fontName='Helvetica-Bold', fontSize=11, textColor=WHITE)),
        Paragraph(f"Rs. {amount:,}",
                  ps('ar', fontName='Helvetica-Bold', fontSize=18,
                     textColor=WHITE, alignment=TA_RIGHT)),
    ]]
    t = Table(amt_row, colWidths=[110 * mm, 60 * mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), DARK),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 13),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 13),
        ('LEFTPADDING', (0, 0), (0, 0), 16),
        ('RIGHTPADDING', (-1, 0), (-1, 0), 16),
    ]))
    story += [t, Spacer(1, 18)]

    # ── FOOTER ──────────────────────────────────────────────
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
    story.append(Spacer(1, 5))
    story.append(Paragraph(
        f"Auto-generated by Car Damage AI Assessment System on {claim_date}. "
        "This estimate is subject to physical verification and insurer approval.",
        s_footer
    ))

    doc.build(story)
    return pdf_name



import easyocr
import re

def check_latlon(image_path):
    reader = easyocr.Reader(['en'])
    ocr_result = reader.readtext(image_path)

    # Combine OCR text
    all_text = " ".join([res[1] for res in ocr_result])

    # Regex pattern
    pattern = r'(\d+\.\d+)\s*([NS])\s+(\d+\.\d+)\s*([EW])'
    match = re.search(pattern, all_text)

    if match:
        lat = float(match.group(1))
        lat_dir = match.group(2)

        lon = float(match.group(3))
        lon_dir = match.group(4)

        # Direction convert
        if lat_dir == 'S':
            lat = -lat
        if lon_dir == 'W':
            lon = -lon

        # Range validation
        if -90 <= lat <= 90 and -180 <= lon <= 180:
            return True, lat, lon   # ✅ success

    # ❌ fail → return image name
    return False, image_path



@app.route("/cardamgeupload", methods=['GET', 'POST'])
def cardamgeupload():
    if request.method == 'POST':
        oname = session.get('uname', 'Unknown')
        info = request.form.get('info', '')

        # Save files
        front_name = save_file(request.files['ffr'])
        back_name = save_file(request.files['fba'])
        left_name = save_file(request.files['fle'])
        right_name = save_file(request.files['fri'])

        images = [front_name, back_name, left_name, right_name]

        # 👉 Loop check
        for img in images:
            result = check_latlon("static/upload/" + img)

            if not result[0]:
                flash("❌ Failed Image: " + img)
                return redirect(url_for('cardamgeupload'))

        # 👉 If all pass
        print("✅ All Images Valid")


        fir_name = save_file(request.files['ffir'])
        # YOLO prediction
        all_detected = []
        for fname in [front_name, back_name, left_name, right_name]:
            all_detected.extend(predict_damage(os.path.join(UPLOAD_FOLDER, fname)))

        claim_amount = estimate_amount(all_detected)
        today = date.today().strftime('%Y-%m-%d')

        conn = mysql.connector.connect(
            user='root',
            password='',
            host='localhost',
            database='26cardamagedb'
        )

        cursor = conn.cursor()

        # 👉 Check last upload date
        cursor.execute("""
            SELECT Date FROM filetb 
            WHERE UserName = %s 
            ORDER BY Date DESC LIMIT 1
        """, (oname,))

        result = cursor.fetchone()

        allow_upload = True

        if result:
            last_date = result[0]

            from datetime import datetime

            today_date = datetime.today().date()

            # DB value normalize
            if isinstance(last_date, datetime):
                last_date = last_date.date()

            diff_days = (today_date - last_date).days

            if diff_days < 180:
                allow_upload = False

        # 👉 If allowed → insert
        if allow_upload:

            cursor.execute("""
                INSERT INTO filetb
                    (UserName, Front, Back, `Left`, `Right`, Fir, Info, Amount, Date, Status)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (oname, front_name, back_name, left_name, right_name,
                  fir_name, info, str(claim_amount), today, 'Pending'))

            conn.commit()
            print("✅ Uploaded Successfully")

        else:
            #print("❌ You can upload only once in 6 months")
            flash("❌ You can upload only once in 6 months")
            return redirect(url_for('cardamgeupload'))

        cursor.close()
        conn.close()




        claim_id = cursor.lastrowid

        # Generate PDF
        pdf_name = generate_claim_pdf(
            claim_id=claim_id, user_name=oname, info=info,
            detected_parts=all_detected, amount=claim_amount,
            claim_date=today,
            front_img=front_name, back_img=back_name,
            left_img=left_name, right_img=right_name,
        )

        # Update DB row with PDF filename
        # Run once in MySQL: ALTER TABLE filetb ADD COLUMN ReportPDF varchar(300) DEFAULT '';
        try:
            cursor.execute("UPDATE filetb SET ReportPDF=%s WHERE id=%s",
                           (pdf_name, claim_id))
            conn.commit()
        except Exception:
            pass  # column not yet added — safe to skip
        finally:
            conn.close()

        flash(
            f'Claim CLM-{claim_id:04d} submitted! '
            f'Parts detected: {list(dict.fromkeys(all_detected)) or ["None"]}. '
            f'Estimated: Rs.{claim_amount:,}. '

        )
        return redirect(url_for('cardamgeupload'))

    return render_template('UploadFile.html', uname=session.get('uname', ''))




@app.route("/FileInfo")
def FileInfo():
    # f'PDF saved at static/reports/{pdf_name}'
    uname = session['uname']

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='26cardamagedb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM filetb where UserName='" + uname + "'")
    data = cur.fetchall()
    return render_template('UFileInfo.html', data=data)






def sendmail(Mailid, message):
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    from email.mime.base import MIMEBase
    from email import encoders

    fromaddr = "projectmailm@gmail.com"
    toaddr = Mailid

    # instance of MIMEMultipart
    msg = MIMEMultipart()

    # storing the senders email address
    msg['From'] = fromaddr

    # storing the receivers email address
    msg['To'] = toaddr

    # storing the subject
    msg['Subject'] = "Alert"

    # string to store the body of the mail
    body = message

    # attach the body with the msg instance
    msg.attach(MIMEText(body, 'plain'))

    # creates SMTP session
    s = smtplib.SMTP('smtp.gmail.com', 587)

    # start TLS for security
    s.starttls()

    # Authentication
    s.login(fromaddr,"tdyr kebi hnyr yzyh")

    # Converts the Multipart msg into a string
    text = msg.as_string()

    # sending the mail
    s.sendmail(fromaddr, toaddr, text)

    # terminating the session
    s.quit()


def sendmsg(targetno,message):
    import requests
    requests.post(
        "http://sms.creativepoint.in/api/push.json?apikey=6555c521622c1&route=transsms&sender=FSSMSS&mobileno=" + targetno + "&text=Dear customer your msg is " + message + "  Sent By FSMSG FSSMSS")


if __name__ == '__main__':
    # app.run(host='0.0.0.0', debug=True, port=5000)
    app.run(debug=True, use_reloader=True)
