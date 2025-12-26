from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route("/teardown.html", methods=['GET', 'POST'])
def TeardDown():
    DBConnection = sqlite3.connect("teardown.db")
    DB = DBConnection.cursor()
#        Result = self.DB.execute("SELECT Location, ImageAttribute, IncrementAttribute FROM RewardLink WHERE RewardID = " % RewardID)
#        Filters = Result.fetchall()  #xXXx
    if request.method == 'POST':
        Action = request.form["action"]
        if Action == "RESET":
            Result = DB.execute("UPDATE Teardown SET Minutes = 15" )
        else:
            ID=int(Action.split(".")[0])
            VAL=int(Action.split(".")[1])
            Result = DB.execute("UPDATE Teardown SET Minutes = Minutes + %s WHERE KidID = %s" % (VAL, ID))
        #return "<html><body><pre>%s,%s</pre></body></html>" % (ID, VAL )

    Result = DB.execute("SELECT Name, Teardown.KidID, Minutes FROM Teardown JOIN Kids ON Kids.KidID = Teardown.KidID")


    HTML = """<html><head><title>Teardown counter</title></head><body>
    <form method="post" action="teardown.html" id="counters">
		<center>"""

    for ii in Result.fetchall():
        HTML += ii[0]
        HTML += """</br>"""
        HTML += """<button form="counters" value="%s.1" name="action"><font size=40>+1</font></button>""" % ii[1]
        HTML += """<button form="counters" value="%s.5" name="action"><font size=40>+5</font></button><br />""" % ii[1]
        HTML += """<font size="55">%s</font><br />""" % ii[2]
        HTML += """<button form="counters" value="%s.-1" name="action"><font size=40>-1</font></button>""" % ii[1]
        HTML += """<button form="counters" value="%s.-5" name="action"><font size=40>-5</font></button><br />""" % ii[1]

    HTML += """</center>
        <button form="counters" value="RESET" name="action">Reset</button><br />
    </form>
</body></html>""" 
    DBConnection.commit()
    DBConnection.close()
    
    return HTML
