var offscreenCan;
var gl;
var Canvas;
var myWorker;
var sessionID;
var tocken;
var sender_browser;
var receiver_browser;
var abc={};
var serverWorker;
window.onload = mainWithThreads;



function receiveInit()
{
  Canvas=document.getElementById("Canvas");
  offscreenCan=Canvas.transferControlToOffscreen();
  myWorker=new Worker("./probeWorker.js"); 
  myWorker.addEventListener('message',handleMessage);
  myWorker.postMessage({ canvas: offscreenCan}, [offscreenCan]);
  
}


function mainWithThreads()
{

  receiveInit();

} 

function handleMessage(msg)
{

}



