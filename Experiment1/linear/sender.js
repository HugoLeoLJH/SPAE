var offscreenCan;
var gl;
var Canvas;
var myWorker;
var current_URL;
var sessionID;
var bar_width=0;
var progress = 0;
var abc={};
var serverWorker;
var flagBar=0;

window.onload = mainWithThreads;

function sendInit()
{
  Canvas=document.getElementById("Canvas");
  offscreenCan=Canvas.transferControlToOffscreen();
  myWorker=new Worker("./senderWorker.js");
  myWorker.addEventListener('message',handleMessage);
  myWorker.postMessage({ canvas: offscreenCan}, [offscreenCan]);

}

function handleSubMessage(msg)
{
  
}

function mainWithThreads()
{
  sendInit();
}

function handleMessage(msg)
{
 
}