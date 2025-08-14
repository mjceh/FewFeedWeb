document.addEventListener('DOMContentLoaded', () => {
    const btn = document.getElementById('btnConfirm');
    const msg = document.getElementById('msg');
    const input = document.getElementById('subcode');

    document.addEventListener('contextmenu', e => e.preventDefault());
    document.addEventListener('keydown', e => {
        if(["F12","Control","Shift"].includes(e.key)) e.preventDefault();
    });

    const token = localStorage.getItem('token');
    if(token && window.location.pathname.endsWith('subscription.html')){
        window.location.href = "main.html";
    }

    if(window.location.pathname.endsWith('main.html') && !token){
        alert("يرجى الاشتراك للوصول للمحتوى");
        window.location.href = "subscription.html";
    }

    if(btn){
        btn.addEventListener('click', () => {
            const code = input.value.trim();
            if(!code){ msg.textContent = "الرجاء إدخال الكود"; return; }

            if(code === "12345"){
                localStorage.setItem('token','VALID_TOKEN_EXAMPLE');
                window.location.href = "main.html";
            } else {
                msg.textContent = "كود غير صالح";
            }
        });
    }

    (function(){
        console.log("Extension simulation loaded");
    })();
});
