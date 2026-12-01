import streamlit as st
import pandas as pd
from io import BytesIO
from datetime import date,timedelta
from engine import evaluate
from storage import save,load
st.set_page_config(page_title='RUIYA Procurement Intelligence',layout='wide')
st.title('RUIYA Procurement Intelligence')
st.caption('EUR, ex-VAT planning model • Human approval required • No automated purchasing')
with st.sidebar:
    if st.button('Load illustrative scenario'):
        save('rfq',dict(part='DEMO-001',condition='New',qty=10,sale=180,max_days=21,confirmed=False,demo=True,source='Illustrative only'))
        for name,unit,freight,duty,days in [('Factory A',65,250,4,14),('Supplier B',105,80,0,5),('Supplier C',125,30,0,2)]:
            save('quote',dict(supplier=name,part='DEMO-001',condition='New',unit=unit,freight=freight,duty=duty,other=50,moq=1,stock=10,days=days,verified=False,compliance=False,source='',expiry=str(date.today()+timedelta(days=30)),demo=True,quality=None,delivery=None))
a,b,c=st.tabs(['Buyer RFQ','Supplier quotations','Decision report'])
with a:
    with st.form('rfq'):
        part=st.text_input('Exact OEM / specification key'); condition=st.selectbox('Condition',['New','Used','Refurbished']); qty=st.number_input('Quantity',1,value=10); sale=st.number_input('Buyer-confirmed unit price EUR ex VAT',0.,value=180.); max_days=st.number_input('Maximum lead time days',1,value=21); source=st.text_input('Buyer evidence URL or reference'); confirmed=st.checkbox('Buyer requirements and price confirmed'); demo=st.checkbox('Simulation',True)
        if st.form_submit_button('Save RFQ'):
            if not part or (confirmed and not source): st.error('Specification and confirmation evidence required')
            else: save('rfq',dict(part=part,condition=condition,qty=qty,sale=sale,max_days=max_days,source=source,confirmed=confirmed,demo=demo)); st.success('Saved')
with b:
    with st.form('quote'):
        supplier=st.text_input('Supplier legal name'); part=st.text_input('Exact OEM / specification key'); condition=st.selectbox('Condition',['New','Used','Refurbished']); unit=st.number_input('Unit price EUR ex VAT',0.); freight=st.number_input('Freight EUR',0.); duty=st.number_input('Verified duty rate %',0.,100.); other=st.number_input('Other order costs EUR',0.); moq=st.number_input('MOQ',1); stock=st.number_input('Available quantity',0); days=st.number_input('Lead time days',0); source=st.text_input('Quotation evidence URL or reference'); expiry=st.date_input('Quote expiry'); verified=st.checkbox('Supplier identity, fit and quotation manually verified'); compliance=st.checkbox('Applicable compliance and import requirements reviewed'); demo=st.checkbox('Simulation',True); measured=st.checkbox('Historical quality and delivery metrics available'); quality=st.number_input('Accepted quality %',0.,100.); delivery=st.number_input('On-time delivery %',0.,100.)
        if st.form_submit_button('Save quotation'):
            if not supplier or not part or (verified and not source): st.error('Supplier, specification and verification evidence required')
            else: save('quote',dict(supplier=supplier,part=part,condition=condition,unit=unit,freight=freight,duty=duty,other=other,moq=moq,stock=stock,days=days,source=source,expiry=str(expiry),verified=verified,compliance=compliance,demo=demo,quality=quality if measured else None,delivery=delivery if measured else None)); st.success('Saved')
with c:
    rfqs=load('rfq'); quotes=load('quote')
    if not rfqs: st.info('Add an RFQ or load the sample scenario.')
    else:
        r=st.selectbox('Select RFQ',rfqs,format_func=lambda x:f"#{x['id']} {x['part']} ({x['qty']} units)")
        matches=[q for q in quotes if q['part'].strip().casefold()==r['part'].strip().casefold() and q['demo']==r['demo']]
        if matches:
            df=pd.DataFrame([evaluate(r,q) for q in matches]).sort_values(['status','landed'],ascending=[False,True]); st.dataframe(df,use_container_width=True); st.warning('Contribution excludes VAT cash-flow, overhead and unlisted costs. Review evidence, fit, Incoterms, tariff classification and legal requirements before quoting.')
            out=BytesIO()
            with pd.ExcelWriter(out,engine='openpyxl') as w: df.to_excel(w,sheet_name='Comparison',index=False); pd.DataFrame([r]).to_excel(w,sheet_name='RFQ',index=False); pd.DataFrame(matches).to_excel(w,sheet_name='Quotes',index=False)
            st.download_button('Export Excel report',out.getvalue(),'procurement_report.xlsx')
        else: st.info('No exact-key quotations in this data category.')
