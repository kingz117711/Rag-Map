// Asset inspection only: native coordinates, geometry and textures; no game scale.
const canvas=document.querySelector('canvas'),gl=canvas.getContext('webgl2',{preserveDrawingBuffer:true,alpha:false,antialias:true});
if(!gl)throw Error('WebGL2 unavailable for source preview');
function shader(type,text){const s=gl.createShader(type);gl.shaderSource(s,text);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));return s;}
const p=gl.createProgram();gl.attachShader(p,shader(gl.VERTEX_SHADER,`#version 300 es
precision highp float;layout(location=0)in vec3 position;layout(location=1)in vec2 uv;layout(location=2)in float shade;uniform vec3 camera;out vec2 tex;out float light;
void main(){vec2 iso=vec2(position.x-position.z,(position.x+position.z)*.5-position.y);vec2 q=(iso-camera.xy)*camera.z;gl_Position=vec4(q.x/256.,-q.y/256.,-(position.x+position.z+position.y)/4000.,1.);tex=vec2(uv.x,1.-uv.y);light=shade;}`));
gl.attachShader(p,shader(gl.FRAGMENT_SHADER,`#version 300 es
precision highp float;in vec2 tex;in float light;uniform sampler2D atlas;uniform bool water;out vec4 color;
void main(){if(water){color=vec4(.10,.25,.25,1.);return;}vec4 c=texture(atlas,tex);if(c.a<.45)discard;color=vec4(c.rgb*(.70+.30*light),c.a);}`));
gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));
const camera=gl.getUniformLocation(p,'camera'),water=gl.getUniformLocation(p,'water');let resources=[];
async function image(url){const image=new Image();image.src=url;await image.decode();return image;}
function batch(data,stride,texture){
 const vao=gl.createVertexArray(),buffer=gl.createBuffer();gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);
 for(const [i,n,o]of [[0,3,0],[1,2,12],[2,1,20]]){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,stride*4,o);}
 let tex=null;if(texture){tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,texture);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);for(const axis of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,axis,gl.CLAMP_TO_EDGE);}
 resources.push({vao,buffer,tex});return{vao,tex,count:data.length/stride};
}
window.renderSource=async source=>{
 if(!/^[a-z0-9_]+$/.test(source))throw Error('Invalid source');
 for(const r of resources){gl.deleteVertexArray(r.vao);gl.deleteBuffer(r.buffer);if(r.tex)gl.deleteTexture(r.tex);}resources=[];
 const root='/source-assets/'+source+'/',pack=await fetch(root+'package.json').then(r=>r.json()),m=await fetch(root+'native-manifest.json').then(r=>r.json());
 const [ground,models,terrainTexture,modelTexture]=await Promise.all([fetch(root+pack.files['terrain.bin']).then(r=>r.arrayBuffer()),fetch(root+pack.files['models.bin']).then(r=>r.arrayBuffer()),image(root+pack.files['atlas.webp']),image(root+pack.files['models.webp'])]);
 const g=new Float32Array(ground),v=new Float32Array(models);let left=Infinity,right=-Infinity,top=Infinity,bottom=-Infinity;
 for(const [data,stride]of [[g,6],[v,m.modelVertexStride]])for(let i=0;i<data.length;i+=stride){const x=data[i]-data[i+2],y=(data[i]+data[i+2])*.5-data[i+1];left=Math.min(left,x);right=Math.max(right,x);top=Math.min(top,y);bottom=Math.max(bottom,y);}
 const terrain=batch(g,6,terrainTexture),scenery=batch(v,m.modelVertexStride,modelTexture);
 gl.viewport(0,0,512,512);gl.clearColor(.08,.13,.10,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.disable(gl.CULL_FACE);gl.disable(gl.BLEND);gl.useProgram(p);gl.uniform3f(camera,(left+right)/2,(top+bottom)/2,Math.min(480/(right-left),480/(bottom-top)));gl.uniform1i(gl.getUniformLocation(p,'atlas'),0);
 function draw(b,isWater=false){gl.uniform1i(water,isWater?1:0);gl.bindVertexArray(b.vao);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,b.tex);gl.drawArrays(gl.TRIANGLES,0,b.count);}
 if(m.water){const level=m.water.level,a=m.width,b=m.height,points=[[0,0],[a,0],[0,b],[0,b],[a,0],[a,b]],data=new Float32Array(points.flatMap(([x,z])=>[x,level,z,0,0,1]));draw(batch(data,6,null),true);}
 draw(terrain);draw(scenery);gl.finish();const error=gl.getError();if(error)throw Error('Source preview GL error '+error);
 return{source,terrainVertices:m.vertices,modelVertices:m.modelVertices,models:m.modelChunks.length,width:512,height:512,scale:'native source; not game calibration'};
};
