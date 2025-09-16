var onScreenCan;
var offscreenCan;
var gl;
var raw_sequence;
var myWorker;
var vertShader;
var fragShader;
var shaderProgram;
var cur_vertex_code;
var numOfVertices;

var fragment_code = `
    precision mediump float;

    void main(void)
    {
        gl_FragColor = vec4(1,0,0,1);
    }
    `;

var vertex_code = `
uniform int cur_stalled_vertex;

float stall_function(){
    float res = 0.01;
  
    for(int j=1; j < 0; j++)
    {
        res = sin(res);
    }
   
    return res;
}

void main(void) {
    gl_Position = vec4(stall_function(),0, 1,1);
    gl_PointSize = 1.0;
}
`;


var cur_fragment_code = `
    precision mediump float;

    void main(void)
    {
        gl_FragColor = vec4(1,0,0,1);
    }
    `;

var cur_vertex_code = `
uniform int cur_stalled_vertex;

float stall_function(){
    float res = 0.01;
  
    for(int j=1; j < 0; j++)
    {
        res = sin(res);
    }
   
    return res;
}

void main(void) {
    gl_Position = vec4(stall_function(),0, 1,1);
    gl_PointSize = 1.0;
}
`;





function initGL(){
  numOfVertices=1;
}


function deleteGL()
{
  gl.deleteShader(vertShader);
  gl.deleteShader(fragShader);
  gl.deleteProgram(shaderProgram);
}


function payloadDrawing(payload)
{
  
  gl.uniform1i(stallVertexIdLocation, 0);
  gl.drawArrays(gl.POINTS, 0, numOfVertices);
  //gl.finish();
  //const promise = new Promise(r => resolve = r)
  offscreenCan.convertToBlob(resolve, 'image/png', 1);
}


function init()
{
 
  initGL();
}

function sendProbe()
{
  probeDrawing();
}

function sendPrepare()
{
  // Vertex shader
  vertShader = gl.createShader(gl.VERTEX_SHADER);
  gl.shaderSource(vertShader, vertex_code);
  gl.compileShader(vertShader);
  var compiled = gl.getShaderParameter(vertShader, gl.COMPILE_STATUS);
  if (!compiled) {
    console.error(gl.getShaderInfoLog(vertShader));
  }

  // Fragment shader
  fragShader = gl.createShader(gl.FRAGMENT_SHADER);
  gl.shaderSource(fragShader, fragment_code);
  gl.compileShader(fragShader);
  compiled = gl.getShaderParameter(fragShader, gl.COMPILE_STATUS);
  if (!compiled) {
      console.error(gl.getShaderInfoLog(fragShader));
  }

  shaderProgram = gl.createProgram();
  gl.attachShader(shaderProgram, vertShader);
  gl.attachShader(shaderProgram, fragShader);
  gl.linkProgram(shaderProgram);
  gl.useProgram(shaderProgram);

  stallVertexIdLocation = gl.getUniformLocation(shaderProgram, "cur_stalled_vertex");

}


function getDelay(payload)
{
  
  cur_vertex_code = vertex_code.replace("$payload$", payload);
  //payloadDrawing(payload);

  gl.uniform1i(stallVertexIdLocation, 0);
  gl.drawArrays(gl.POINTS, 0, numOfVertices);
  const promise = new Promise(r => resolve = r)

  let startTime=Date.now();
  offscreenCan.convertToBlob(resolve, 'image/png', 1);
  let endTime=Date.now();
  let delay=endTime-startTime;

  //console.log("delay= ",delay);
  deleteGL();
  return delay;
}




function handleMessage(msg)
{

}

function receiveBegin()
{
  initGL();
  sendPrepare();
}





function go_receive()
{
  receive_cycle();
}



onmessage=(e)=>{
  if(typeof(e.data)=='string')
  {

  }else
  {
    offscreenCan=e.data.canvas;
    gl=offscreenCan.getContext("webgl");
    receiveBegin()
    go_receive()
  }
} 
var num=0;
function receive_cycle()
{
	while(1)
	{
		let delay=getDelay(0);
    if(delay>50)
    {
		  console.log("delay= ",delay, "num=", num++);
    }else{
      console.log("delay= ",delay);
    }
    if(num>=50){
      break;
    }
	}
}