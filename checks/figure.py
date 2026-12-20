"""Regenerate the graph illustration. Use from the repository root."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

c=Canvas("preprints/001/books.pdf",pagesize=(420,115),invariant=True)
c.setTitle("Book graphs on three and four plaquettes")
c.setAuthor("Research draft")
ink=HexColor("#172b34")
muted=HexColor("#415862")
spine=HexColor("#984225")
c.setLineCap(1)
c.setLineJoin(1)
for p,o in [(3,101),(4,319)]:
    a,b=(o-75,64),(o+75,64)
    for i,y in enumerate(([39,18,-30] if p==3 else [39,18,-18,-39])):
        l,r=(o-43,64+y),(o+43,64+y)
        c.setStrokeColor(muted)
        c.setLineWidth(1.1)
        for v,w in [(a,l),(l,r),(r,b)]:
            c.line(*v,*w)
        c.setFillColor(ink)
        for v in [l,r]:
            c.circle(*v,2.15,fill=1,stroke=0)
    c.setLineWidth(2.3)
    c.setStrokeColor(spine)
    c.line(*a,*b)
    c.setFillColor(spine)
    c.setFont('Times-Italic',10)
    c.drawCentredString(o,69,'e')
    c.setFillColor(ink)
    c.setFont('Times-Italic',10)
    for v,delta,text in [(a,-10,'A'),(b,10,'B')]:
        c.circle(*v,2.8,fill=1,stroke=0)
        c.drawCentredString(v[0]+delta,v[1]-3,text)
    c.setFont("Times-Roman",10)
    c.drawCentredString(o,5,f"{p} plaquettes, {1+3*p} links")
c.showPage()
c.save()
