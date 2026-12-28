"""Für Pläne ohne 3D-Modell: das Titelbild ist eine gezeichnete Ansicht."""
import base64,bauplan
def titelbild(svg):
    s=svg.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1)
    w,h=s.split('viewBox="0 0 ')[1].split('"')[0].split()
    s=s.replace('width="100%"',f'width="{w}" height="{h}"',1)
    bauplan.render=lambda **kw:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
