<!DOCTYPE html>

<html lang="ru">

<head>

<meta charset="UTF-8">

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>ZupixUp</title>

<script src="https://telegram.org/js/telegram-web-app.js"></script>

<style>

*{box-sizing:border-box}

body{

 margin:0;background:#100e18;color:white;

 font-family:Arial,sans-serif;padding:20px;

}

.header{display:flex;justify-content:space-between;align-items:center}

.logo{font-size:27px;font-weight:800;color:#c5a1ff}

.card{

 background:#211b30;border-radius:20px;

 padding:20px;margin-top:20px;

 border:1px solid #382c4c;

}

.balance{font-size:34px;font-weight:bold;margin-top:10px}

.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}

.item{

 background:#211b30;border:1px solid #382c4c;

 border-radius:18px;padding:22px 10px;

 text-align:center;cursor:pointer;

}

.emoji{font-size:34px;margin-bottom:10px}

.item:active{background:#39264f}

button{

 width:100%;padding:16px;border:0;border-radius:14px;

 background:#9565dc;color:white;font-size:16px;

 margin-top:15px;

}

#content{margin-top:20px}

.muted{color:#aaa}

</style>

</head>

<body>

<div class="header">

 <div class="logo">💜 ZupixUp</div>

 <div>👤 Профиль</div>

</div>

<div class="card">

 <div class="muted">ТВОЙ БАЛАНС</div>

 <div class="balance">⭐ 100</div>

 <div class="muted">Добро пожаловать!</div>

</div>

<div class="grid">

 <div class="item" onclick="openPage('gifts')">

  <div class="emoji">🎁</div>Подарки

 </div>

 <div class="item" onclick="openPage('inventory')">

  <div class="emoji">📦</div>Инвентарь

 </div>

 <div class="item" onclick="openPage('tasks')">

  <div class="emoji">🎯</div>Задания

 </div>

 <div class="item" onclick="openPage('upgrade')">

  <div class="emoji">⬆️</div>Апгрейд

 </div>

 <div class="item" onclick="openPage('cases')">

  <div class="emoji">💎</div>Кейсы

 </div>

 <div class="item" onclick="openPage('profile')">

  <div class="emoji">👤</div>Профиль

 </div>

</div>

<div id="content"></div>

<script>

const tg=window.Telegram.WebApp;

tg.ready();

tg.expand();

function openPage(page){

 const pages={

 gifts:['🎁 Подарки','Здесь будет каталог Telegram-подарков.'],

 inventory:['📦 Инвентарь','Здесь будут храниться твои предметы.'],

 tasks:['🎯 Задания','Здесь будут ежедневные задания.'],

 upgrade:['⬆️ Апгрейд','Здесь будет улучшение предметов.'],

 cases:['💎 Кейсы','Здесь будут кейсы с заранее указанными наградами.'],

 profile:['👤 Профиль','Твой профиль ZupixUp.']

 };

 const p=pages[page];

 document.getElementById('content').innerHTML=

 '<div class="card"><h2>'+p[0]+'</h2><p class="muted">'+p[1]+'</p></div>';

}

</script>

</body>

</html>
