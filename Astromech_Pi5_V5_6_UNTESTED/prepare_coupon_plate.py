"""Produce a coupon-only Bambu project from the tested core preset."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile
root=Path(__file__).resolve().parent
source=root/'Astromech_Pi5_V5_6_H2C_PREP_UNTESTED.3mf'
target=root/'Fastener_Test_Coupon_H2C_PREP_UNTESTED.3mf'
with ZipFile(source) as src:
    settings=ET.fromstring(src.read('Metadata/model_settings.config'))
    coupon=next(o for o in settings.findall('object') if any(m.get('value')=='Mounting_coupon_V5_6_UNTESTED.stl' for m in o.findall('metadata')))
    oid=coupon.get('id')
    for o in settings.findall('object'):
        if o is not coupon:settings.remove(o)
    first,second=settings.findall('plate');settings.remove(second)
    for instance in first.findall('model_instance'):
        if not any(m.get('key')=='object_id' and m.get('value')==oid for m in instance.findall('metadata')):first.remove(instance)
    for m in first.findall('metadata'):
        if m.get('key')=='plater_name':m.set('value','Fastener fit coupon only')
    a=settings.find('assemble')
    if a is not None:settings.remove(a)
    main=src.read('3D/3dmodel.model').decode()
    main=re.sub(r'<object id="\d+"[^>]*>.*?</object>',lambda m:m.group(0) if re.search(r'<object id="(\d+)"',m.group(0))[1]==oid else '',main,flags=re.S)
    main=re.sub(r'<item\b[^>]*?/>',lambda m:m.group(0) if re.search(r'objectid="(\d+)"',m.group(0))[1]==oid else '',main)
    updates={'3D/3dmodel.model':main.encode(),'Metadata/model_settings.config':ET.tostring(settings,encoding='utf-8',xml_declaration=True)}
    with ZipFile(target,'w') as dst:
        for entry in src.infolist():dst.writestr(entry,updates.get(entry.filename,src.read(entry.filename)))
