/* Sitenin vurgu rengi. Yayındaki renk SITE_RENK; önizlemede ana sayfadaki renk seçici (pe_pal) her sayfaya taşınır. */
(function(){var SITE_RENK='nane';
 var P={nane:'#68F5B2',pudra:'#F6B8C6',lavanta:'#C7B9FF',seftali:'#FFC3A0',buz:'#A9DBFF',sampanya:'#EAD7B7',gul:'#E592A6'};
 window.SITE_RENK=SITE_RENK;var canli=/payidarevent\.com\.tr$/.test(location.hostname),k=SITE_RENK;
 if(!canli){try{k=localStorage.getItem('pe_pal')||k}catch(e){}document.documentElement.classList.add('onizleme')}
 document.documentElement.style.setProperty('--acc',P[k]||P.nane);document.documentElement.style.setProperty('--accInk','#0b0b0b');})();
