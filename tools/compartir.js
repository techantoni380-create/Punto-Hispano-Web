// Imagen que sale al compartir un enlace (WhatsApp, redes), una por idioma.
// Solo hace falta ejecutarlo si cambian el logo o los textos: node tools/compartir.js (necesita Playwright).
const {chromium}=require('playwright'),fs=require('fs');const D=require('path').join(__dirname,'../dist/assets');
const b64=(f,m)=>`data:${m};base64,`+fs.readFileSync(D+f).toString('base64');
const T={es:['Tu próximo paso en Suiza','Gestoría · Seguros · Vivienda · Idiomas'],de:['Ihr nächster Schritt in der Schweiz','Treuhand · Versicherungen · Wohnen · Sprachen'],fr:['Votre prochaine étape en Suisse','Fiduciaire · Assurances · Logement · Langues'],it:['Il tuo prossimo passo in Svizzera','Fiduciaria · Assicurazioni · Alloggi · Lingue'],pt:['O teu próximo passo na Suíça','Assessoria · Seguros · Habitação · Línguas'],en:['Your next step in Switzerland','Admin services · Insurance · Housing · Languages']};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1200,height:630}});
for(const l in T){await p.setContent(`<style>@font-face{font-family:I;src:url(${b64('/fonts/inter.woff2','font/woff2')});font-weight:100 900}*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff;font-family:I;color:#252525;text-align:center;border-bottom:22px solid #AC0808}
.b{display:flex;align-items:center;gap:34px}.b img{width:250px}.b span{font-weight:800;font-size:82px;line-height:.98;text-align:left;letter-spacing:-.02em}h1{font-weight:300;font-size:50px;letter-spacing:-.035em;margin-top:52px}p{font-size:27px;color:#666;margin-top:18px}</style><div class=b><img src="${b64('/img/logo.png','image/png')}"><span>PUNTO<br>HISPANO</span></div><h1>${T[l][0]}</h1><p>${T[l][1]}</p>`);
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${D}/img/compartir-${l}.jpg`,type:'jpeg',quality:88});}
await b.close()})()
