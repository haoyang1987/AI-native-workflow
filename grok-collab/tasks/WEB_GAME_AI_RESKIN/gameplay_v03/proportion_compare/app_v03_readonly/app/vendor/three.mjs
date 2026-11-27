/**
 * @license
 * Copyright 2010-2025 Three.js Authors
 * SPDX-License-Identifier: MIT
 */var HD=0,Ts=1,TD=2;var eE=1,xD=2,tC=3,Vg=0,ag=1,Yg=2,YC=0,hB=1,xs=2,bs=3,Os=4,bD=5,PC=100,OD=101,_D=102,ZD=103,vD=104,PD=200,WD=201,jD=202,VD=203,Wo=204,jo=205,XD=206,zD=207,$D=208,Ar=209,Ir=210,gr=211,Cr=212,Br=213,Qr=214,rt=0,MQ=1,ht=2,cB=3,ct=4,wt=5,St=6,lt=7,_s=0,ir=1,Er=2,qC=0,or=1,tr=2,er=3,sr=4,ar=5,nr=6,Dr=7,ds="attached",rr="detached",Zs=300,FB=301,JB=302,yt=303,Gt=304,sE=306,WC=1e3,gC=1001,oQ=1002,gg=1003,kt=1004;var pB=1005;var eg=1006,KQ=1007;var Xg=1008;var zg=1009,vs=1010,Ps=1011,UQ=1012,Mt=1013,eC=1014,qg=1015,NQ=1016,Kt=1017,Ut=1018,FQ=1020,Ws=35902,js=35899,Vs=1021,Xs=1022,Ng=1023,tQ=1026,JQ=1027,Nt=1028,Ft=1029,zs=1030,Jt=1031;var pt=1033,aE=33776,nE=33777,DE=33778,rE=33779,Rt=35840,dt=35841,ut=35842,ft=35843,Yt=36196,qt=37492,Lt=37496,mt=37808,Ht=37809,Tt=37810,xt=37811,bt=37812,Ot=37813,_t=37814,Zt=37815,vt=37816,Pt=37817,Wt=37818,jt=37819,Vt=37820,Xt=37821,zt=36492,$t=36494,Ae=36495,Ie=36283,ge=36284,Ce=36285,Be=36286,hr=2200,cr=2201,wr=2202,wB=2300,SB=2301,Po=2302,DB=2400,rB=2401,qi=2402,Qe=2500,Sr=2501,$s=0,hE=1,pQ=2,lr=3200,yr=3201;var Aa=0,Gr=1,LC="",dI="srgb",Cg="srgb-linear",Li="linear",rI="srgb";var nB=7680;var us=519,kr=512,Mr=513,Kr=514,Ia=515,Ur=516,Nr=517,Fr=518,Jr=519,Vo=35044;var ga="300 es",Wg=2e3,mi=2001;var BC=class{addEventListener(A,I){this._listeners===void 0&&(this._listeners={});let g=this._listeners;g[A]===void 0&&(g[A]=[]),g[A].indexOf(I)===-1&&g[A].push(I)}hasEventListener(A,I){let g=this._listeners;return g===void 0?!1:g[A]!==void 0&&g[A].indexOf(I)!==-1}removeEventListener(A,I){let g=this._listeners;if(g===void 0)return;let C=g[A];if(C!==void 0){let Q=C.indexOf(I);Q!==-1&&C.splice(Q,1)}}dispatchEvent(A){let I=this._listeners;if(I===void 0)return;let g=I[A.type];if(g!==void 0){A.target=this;let C=g.slice(0);for(let Q=0,i=C.length;Q<i;Q++)C[Q].call(this,A);A.target=null}}},Bg=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],CD=1234567,fi=Math.PI/180,lB=180/Math.PI;function jg(){let B=Math.random()*4294967295|0,A=Math.random()*4294967295|0,I=Math.random()*4294967295|0,g=Math.random()*4294967295|0;return(Bg[B&255]+Bg[B>>8&255]+Bg[B>>16&255]+Bg[B>>24&255]+"-"+Bg[A&255]+Bg[A>>8&255]+"-"+Bg[A>>16&15|64]+Bg[A>>24&255]+"-"+Bg[I&63|128]+Bg[I>>8&255]+"-"+Bg[I>>16&255]+Bg[I>>24&255]+Bg[g&255]+Bg[g>>8&255]+Bg[g>>16&255]+Bg[g>>24&255]).toLowerCase()}function II(B,A,I){return Math.max(A,Math.min(I,B))}function Ca(B,A){return(B%A+A)%A}function gc(B,A,I,g,C){return g+(B-A)*(C-g)/(I-A)}function Cc(B,A,I){return B!==A?(I-B)/(A-B):0}function Yi(B,A,I){return(1-I)*B+I*A}function Bc(B,A,I,g){return Yi(B,A,1-Math.exp(-I*g))}function Qc(B,A=1){return A-Math.abs(Ca(B,A*2)-A)}function ic(B,A,I){return B<=A?0:B>=I?1:(B=(B-A)/(I-A),B*B*(3-2*B))}function Ec(B,A,I){return B<=A?0:B>=I?1:(B=(B-A)/(I-A),B*B*B*(B*(B*6-15)+10))}function oc(B,A){return B+Math.floor(Math.random()*(A-B+1))}function tc(B,A){return B+Math.random()*(A-B)}function ec(B){return B*(.5-Math.random())}function sc(B){B!==void 0&&(CD=B);let A=CD+=1831565813;return A=Math.imul(A^A>>>15,A|1),A^=A+Math.imul(A^A>>>7,A|61),((A^A>>>14)>>>0)/4294967296}function ac(B){return B*fi}function nc(B){return B*lB}function Dc(B){return(B&B-1)===0&&B!==0}function rc(B){return Math.pow(2,Math.ceil(Math.log(B)/Math.LN2))}function hc(B){return Math.pow(2,Math.floor(Math.log(B)/Math.LN2))}function cc(B,A,I,g,C){let Q=Math.cos,i=Math.sin,E=Q(I/2),o=i(I/2),t=Q((A+g)/2),e=i((A+g)/2),s=Q((A-g)/2),a=i((A-g)/2),n=Q((g-A)/2),c=i((g-A)/2);switch(C){case"XYX":B.set(E*e,o*s,o*a,E*t);break;case"YZY":B.set(o*a,E*e,o*s,E*t);break;case"ZXZ":B.set(o*s,o*a,E*e,E*t);break;case"XZX":B.set(E*e,o*c,o*n,E*t);break;case"YXY":B.set(o*n,E*e,o*c,E*t);break;case"ZYZ":B.set(o*c,o*n,E*e,E*t);break;default:console.warn("THREE.MathUtils: .setQuaternionFromProperEuler() encountered an unknown order: "+C)}}function Pg(B,A){switch(A.constructor){case Float32Array:return B;case Uint32Array:return B/4294967295;case Uint16Array:return B/65535;case Uint8Array:return B/255;case Int32Array:return Math.max(B/2147483647,-1);case Int16Array:return Math.max(B/32767,-1);case Int8Array:return Math.max(B/127,-1);default:throw new Error("Invalid component type.")}}function DI(B,A){switch(A.constructor){case Float32Array:return B;case Uint32Array:return Math.round(B*4294967295);case Uint16Array:return Math.round(B*65535);case Uint8Array:return Math.round(B*255);case Int32Array:return Math.round(B*2147483647);case Int16Array:return Math.round(B*32767);case Int8Array:return Math.round(B*127);default:throw new Error("Invalid component type.")}}var $C={DEG2RAD:fi,RAD2DEG:lB,generateUUID:jg,clamp:II,euclideanModulo:Ca,mapLinear:gc,inverseLerp:Cc,lerp:Yi,damp:Bc,pingpong:Qc,smoothstep:ic,smootherstep:Ec,randInt:oc,randFloat:tc,randFloatSpread:ec,seededRandom:sc,degToRad:ac,radToDeg:nc,isPowerOfTwo:Dc,ceilPowerOfTwo:rc,floorPowerOfTwo:hc,setQuaternionFromProperEuler:cc,normalize:DI,denormalize:Pg},WA=class B{constructor(A=0,I=0){B.prototype.isVector2=!0,this.x=A,this.y=I}get width(){return this.x}set width(A){this.x=A}get height(){return this.y}set height(A){this.y=A}set(A,I){return this.x=A,this.y=I,this}setScalar(A){return this.x=A,this.y=A,this}setX(A){return this.x=A,this}setY(A){return this.y=A,this}setComponent(A,I){switch(A){case 0:this.x=I;break;case 1:this.y=I;break;default:throw new Error("index is out of range: "+A)}return this}getComponent(A){switch(A){case 0:return this.x;case 1:return this.y;default:throw new Error("index is out of range: "+A)}}clone(){return new this.constructor(this.x,this.y)}copy(A){return this.x=A.x,this.y=A.y,this}add(A){return this.x+=A.x,this.y+=A.y,this}addScalar(A){return this.x+=A,this.y+=A,this}addVectors(A,I){return this.x=A.x+I.x,this.y=A.y+I.y,this}addScaledVector(A,I){return this.x+=A.x*I,this.y+=A.y*I,this}sub(A){return this.x-=A.x,this.y-=A.y,this}subScalar(A){return this.x-=A,this.y-=A,this}subVectors(A,I){return this.x=A.x-I.x,this.y=A.y-I.y,this}multiply(A){return this.x*=A.x,this.y*=A.y,this}multiplyScalar(A){return this.x*=A,this.y*=A,this}divide(A){return this.x/=A.x,this.y/=A.y,this}divideScalar(A){return this.multiplyScalar(1/A)}applyMatrix3(A){let I=this.x,g=this.y,C=A.elements;return this.x=C[0]*I+C[3]*g+C[6],this.y=C[1]*I+C[4]*g+C[7],this}min(A){return this.x=Math.min(this.x,A.x),this.y=Math.min(this.y,A.y),this}max(A){return this.x=Math.max(this.x,A.x),this.y=Math.max(this.y,A.y),this}clamp(A,I){return this.x=II(this.x,A.x,I.x),this.y=II(this.y,A.y,I.y),this}clampScalar(A,I){return this.x=II(this.x,A,I),this.y=II(this.y,A,I),this}clampLength(A,I){let g=this.length();return this.divideScalar(g||1).multiplyScalar(II(g,A,I))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(A){return this.x*A.x+this.y*A.y}cross(A){return this.x*A.y-this.y*A.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(A){let I=Math.sqrt(this.lengthSq()*A.lengthSq());if(I===0)return Math.PI/2;let g=this.dot(A)/I;return Math.acos(II(g,-1,1))}distanceTo(A){return Math.sqrt(this.distanceToSquared(A))}distanceToSquared(A){let I=this.x-A.x,g=this.y-A.y;return I*I+g*g}manhattanDistanceTo(A){return Math.abs(this.x-A.x)+Math.abs(this.y-A.y)}setLength(A){return this.normalize().multiplyScalar(A)}lerp(A,I){return this.x+=(A.x-this.x)*I,this.y+=(A.y-this.y)*I,this}lerpVectors(A,I,g){return this.x=A.x+(I.x-A.x)*g,this.y=A.y+(I.y-A.y)*g,this}equals(A){return A.x===this.x&&A.y===this.y}fromArray(A,I=0){return this.x=A[I],this.y=A[I+1],this}toArray(A=[],I=0){return A[I]=this.x,A[I+1]=this.y,A}fromBufferAttribute(A,I){return this.x=A.getX(I),this.y=A.getY(I),this}rotateAround(A,I){let g=Math.cos(I),C=Math.sin(I),Q=this.x-A.x,i=this.y-A.y;return this.x=Q*g-i*C+A.x,this.y=Q*C+i*g+A.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},MI=class{constructor(A=0,I=0,g=0,C=1){this.isQuaternion=!0,this._x=A,this._y=I,this._z=g,this._w=C}static slerpFlat(A,I,g,C,Q,i,E){let o=g[C+0],t=g[C+1],e=g[C+2],s=g[C+3],a=Q[i+0],n=Q[i+1],c=Q[i+2],w=Q[i+3];if(E===0){A[I+0]=o,A[I+1]=t,A[I+2]=e,A[I+3]=s;return}if(E===1){A[I+0]=a,A[I+1]=n,A[I+2]=c,A[I+3]=w;return}if(s!==w||o!==a||t!==n||e!==c){let h=1-E,r=o*a+t*n+e*c+s*w,k=r>=0?1:-1,l=1-r*r;if(l>Number.EPSILON){let U=Math.sqrt(l),N=Math.atan2(U,r*k);h=Math.sin(h*N)/U,E=Math.sin(E*N)/U}let S=E*k;if(o=o*h+a*S,t=t*h+n*S,e=e*h+c*S,s=s*h+w*S,h===1-E){let U=1/Math.sqrt(o*o+t*t+e*e+s*s);o*=U,t*=U,e*=U,s*=U}}A[I]=o,A[I+1]=t,A[I+2]=e,A[I+3]=s}static multiplyQuaternionsFlat(A,I,g,C,Q,i){let E=g[C],o=g[C+1],t=g[C+2],e=g[C+3],s=Q[i],a=Q[i+1],n=Q[i+2],c=Q[i+3];return A[I]=E*c+e*s+o*n-t*a,A[I+1]=o*c+e*a+t*s-E*n,A[I+2]=t*c+e*n+E*a-o*s,A[I+3]=e*c-E*s-o*a-t*n,A}get x(){return this._x}set x(A){this._x=A,this._onChangeCallback()}get y(){return this._y}set y(A){this._y=A,this._onChangeCallback()}get z(){return this._z}set z(A){this._z=A,this._onChangeCallback()}get w(){return this._w}set w(A){this._w=A,this._onChangeCallback()}set(A,I,g,C){return this._x=A,this._y=I,this._z=g,this._w=C,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(A){return this._x=A.x,this._y=A.y,this._z=A.z,this._w=A.w,this._onChangeCallback(),this}setFromEuler(A,I=!0){let g=A._x,C=A._y,Q=A._z,i=A._order,E=Math.cos,o=Math.sin,t=E(g/2),e=E(C/2),s=E(Q/2),a=o(g/2),n=o(C/2),c=o(Q/2);switch(i){case"XYZ":this._x=a*e*s+t*n*c,this._y=t*n*s-a*e*c,this._z=t*e*c+a*n*s,this._w=t*e*s-a*n*c;break;case"YXZ":this._x=a*e*s+t*n*c,this._y=t*n*s-a*e*c,this._z=t*e*c-a*n*s,this._w=t*e*s+a*n*c;break;case"ZXY":this._x=a*e*s-t*n*c,this._y=t*n*s+a*e*c,this._z=t*e*c+a*n*s,this._w=t*e*s-a*n*c;break;case"ZYX":this._x=a*e*s-t*n*c,this._y=t*n*s+a*e*c,this._z=t*e*c-a*n*s,this._w=t*e*s+a*n*c;break;case"YZX":this._x=a*e*s+t*n*c,this._y=t*n*s+a*e*c,this._z=t*e*c-a*n*s,this._w=t*e*s-a*n*c;break;case"XZY":this._x=a*e*s-t*n*c,this._y=t*n*s-a*e*c,this._z=t*e*c+a*n*s,this._w=t*e*s+a*n*c;break;default:console.warn("THREE.Quaternion: .setFromEuler() encountered an unknown order: "+i)}return I===!0&&this._onChangeCallback(),this}setFromAxisAngle(A,I){let g=I/2,C=Math.sin(g);return this._x=A.x*C,this._y=A.y*C,this._z=A.z*C,this._w=Math.cos(g),this._onChangeCallback(),this}setFromRotationMatrix(A){let I=A.elements,g=I[0],C=I[4],Q=I[8],i=I[1],E=I[5],o=I[9],t=I[2],e=I[6],s=I[10],a=g+E+s;if(a>0){let n=.5/Math.sqrt(a+1);this._w=.25/n,this._x=(e-o)*n,this._y=(Q-t)*n,this._z=(i-C)*n}else if(g>E&&g>s){let n=2*Math.sqrt(1+g-E-s);this._w=(e-o)/n,this._x=.25*n,this._y=(C+i)/n,this._z=(Q+t)/n}else if(E>s){let n=2*Math.sqrt(1+E-g-s);this._w=(Q-t)/n,this._x=(C+i)/n,this._y=.25*n,this._z=(o+e)/n}else{let n=2*Math.sqrt(1+s-g-E);this._w=(i-C)/n,this._x=(Q+t)/n,this._y=(o+e)/n,this._z=.25*n}return this._onChangeCallback(),this}setFromUnitVectors(A,I){let g=A.dot(I)+1;return g<1e-8?(g=0,Math.abs(A.x)>Math.abs(A.z)?(this._x=-A.y,this._y=A.x,this._z=0,this._w=g):(this._x=0,this._y=-A.z,this._z=A.y,this._w=g)):(this._x=A.y*I.z-A.z*I.y,this._y=A.z*I.x-A.x*I.z,this._z=A.x*I.y-A.y*I.x,this._w=g),this.normalize()}angleTo(A){return 2*Math.acos(Math.abs(II(this.dot(A),-1,1)))}rotateTowards(A,I){let g=this.angleTo(A);if(g===0)return this;let C=Math.min(1,I/g);return this.slerp(A,C),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(A){return this._x*A._x+this._y*A._y+this._z*A._z+this._w*A._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let A=this.length();return A===0?(this._x=0,this._y=0,this._z=0,this._w=1):(A=1/A,this._x=this._x*A,this._y=this._y*A,this._z=this._z*A,this._w=this._w*A),this._onChangeCallback(),this}multiply(A){return this.multiplyQuaternions(this,A)}premultiply(A){return this.multiplyQuaternions(A,this)}multiplyQuaternions(A,I){let g=A._x,C=A._y,Q=A._z,i=A._w,E=I._x,o=I._y,t=I._z,e=I._w;return this._x=g*e+i*E+C*t-Q*o,this._y=C*e+i*o+Q*E-g*t,this._z=Q*e+i*t+g*o-C*E,this._w=i*e-g*E-C*o-Q*t,this._onChangeCallback(),this}slerp(A,I){if(I===0)return this;if(I===1)return this.copy(A);let g=this._x,C=this._y,Q=this._z,i=this._w,E=i*A._w+g*A._x+C*A._y+Q*A._z;if(E<0?(this._w=-A._w,this._x=-A._x,this._y=-A._y,this._z=-A._z,E=-E):this.copy(A),E>=1)return this._w=i,this._x=g,this._y=C,this._z=Q,this;let o=1-E*E;if(o<=Number.EPSILON){let n=1-I;return this._w=n*i+I*this._w,this._x=n*g+I*this._x,this._y=n*C+I*this._y,this._z=n*Q+I*this._z,this.normalize(),this}let t=Math.sqrt(o),e=Math.atan2(t,E),s=Math.sin((1-I)*e)/t,a=Math.sin(I*e)/t;return this._w=i*s+this._w*a,this._x=g*s+this._x*a,this._y=C*s+this._y*a,this._z=Q*s+this._z*a,this._onChangeCallback(),this}slerpQuaternions(A,I,g){return this.copy(A).slerp(I,g)}random(){let A=2*Math.PI*Math.random(),I=2*Math.PI*Math.random(),g=Math.random(),C=Math.sqrt(1-g),Q=Math.sqrt(g);return this.set(C*Math.sin(A),C*Math.cos(A),Q*Math.sin(I),Q*Math.cos(I))}equals(A){return A._x===this._x&&A._y===this._y&&A._z===this._z&&A._w===this._w}fromArray(A,I=0){return this._x=A[I],this._y=A[I+1],this._z=A[I+2],this._w=A[I+3],this._onChangeCallback(),this}toArray(A=[],I=0){return A[I]=this._x,A[I+1]=this._y,A[I+2]=this._z,A[I+3]=this._w,A}fromBufferAttribute(A,I){return this._x=A.getX(I),this._y=A.getY(I),this._z=A.getZ(I),this._w=A.getW(I),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(A){return this._onChangeCallback=A,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},f=class B{constructor(A=0,I=0,g=0){B.prototype.isVector3=!0,this.x=A,this.y=I,this.z=g}set(A,I,g){return g===void 0&&(g=this.z),this.x=A,this.y=I,this.z=g,this}setScalar(A){return this.x=A,this.y=A,this.z=A,this}setX(A){return this.x=A,this}setY(A){return this.y=A,this}setZ(A){return this.z=A,this}setComponent(A,I){switch(A){case 0:this.x=I;break;case 1:this.y=I;break;case 2:this.z=I;break;default:throw new Error("index is out of range: "+A)}return this}getComponent(A){switch(A){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("index is out of range: "+A)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(A){return this.x=A.x,this.y=A.y,this.z=A.z,this}add(A){return this.x+=A.x,this.y+=A.y,this.z+=A.z,this}addScalar(A){return this.x+=A,this.y+=A,this.z+=A,this}addVectors(A,I){return this.x=A.x+I.x,this.y=A.y+I.y,this.z=A.z+I.z,this}addScaledVector(A,I){return this.x+=A.x*I,this.y+=A.y*I,this.z+=A.z*I,this}sub(A){return this.x-=A.x,this.y-=A.y,this.z-=A.z,this}subScalar(A){return this.x-=A,this.y-=A,this.z-=A,this}subVectors(A,I){return this.x=A.x-I.x,this.y=A.y-I.y,this.z=A.z-I.z,this}multiply(A){return this.x*=A.x,this.y*=A.y,this.z*=A.z,this}multiplyScalar(A){return this.x*=A,this.y*=A,this.z*=A,this}multiplyVectors(A,I){return this.x=A.x*I.x,this.y=A.y*I.y,this.z=A.z*I.z,this}applyEuler(A){return this.applyQuaternion(BD.setFromEuler(A))}applyAxisAngle(A,I){return this.applyQuaternion(BD.setFromAxisAngle(A,I))}applyMatrix3(A){let I=this.x,g=this.y,C=this.z,Q=A.elements;return this.x=Q[0]*I+Q[3]*g+Q[6]*C,this.y=Q[1]*I+Q[4]*g+Q[7]*C,this.z=Q[2]*I+Q[5]*g+Q[8]*C,this}applyNormalMatrix(A){return this.applyMatrix3(A).normalize()}applyMatrix4(A){let I=this.x,g=this.y,C=this.z,Q=A.elements,i=1/(Q[3]*I+Q[7]*g+Q[11]*C+Q[15]);return this.x=(Q[0]*I+Q[4]*g+Q[8]*C+Q[12])*i,this.y=(Q[1]*I+Q[5]*g+Q[9]*C+Q[13])*i,this.z=(Q[2]*I+Q[6]*g+Q[10]*C+Q[14])*i,this}applyQuaternion(A){let I=this.x,g=this.y,C=this.z,Q=A.x,i=A.y,E=A.z,o=A.w,t=2*(i*C-E*g),e=2*(E*I-Q*C),s=2*(Q*g-i*I);return this.x=I+o*t+i*s-E*e,this.y=g+o*e+E*t-Q*s,this.z=C+o*s+Q*e-i*t,this}project(A){return this.applyMatrix4(A.matrixWorldInverse).applyMatrix4(A.projectionMatrix)}unproject(A){return this.applyMatrix4(A.projectionMatrixInverse).applyMatrix4(A.matrixWorld)}transformDirection(A){let I=this.x,g=this.y,C=this.z,Q=A.elements;return this.x=Q[0]*I+Q[4]*g+Q[8]*C,this.y=Q[1]*I+Q[5]*g+Q[9]*C,this.z=Q[2]*I+Q[6]*g+Q[10]*C,this.normalize()}divide(A){return this.x/=A.x,this.y/=A.y,this.z/=A.z,this}divideScalar(A){return this.multiplyScalar(1/A)}min(A){return this.x=Math.min(this.x,A.x),this.y=Math.min(this.y,A.y),this.z=Math.min(this.z,A.z),this}max(A){return this.x=Math.max(this.x,A.x),this.y=Math.max(this.y,A.y),this.z=Math.max(this.z,A.z),this}clamp(A,I){return this.x=II(this.x,A.x,I.x),this.y=II(this.y,A.y,I.y),this.z=II(this.z,A.z,I.z),this}clampScalar(A,I){return this.x=II(this.x,A,I),this.y=II(this.y,A,I),this.z=II(this.z,A,I),this}clampLength(A,I){let g=this.length();return this.divideScalar(g||1).multiplyScalar(II(g,A,I))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(A){return this.x*A.x+this.y*A.y+this.z*A.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(A){return this.normalize().multiplyScalar(A)}lerp(A,I){return this.x+=(A.x-this.x)*I,this.y+=(A.y-this.y)*I,this.z+=(A.z-this.z)*I,this}lerpVectors(A,I,g){return this.x=A.x+(I.x-A.x)*g,this.y=A.y+(I.y-A.y)*g,this.z=A.z+(I.z-A.z)*g,this}cross(A){return this.crossVectors(this,A)}crossVectors(A,I){let g=A.x,C=A.y,Q=A.z,i=I.x,E=I.y,o=I.z;return this.x=C*o-Q*E,this.y=Q*i-g*o,this.z=g*E-C*i,this}projectOnVector(A){let I=A.lengthSq();if(I===0)return this.set(0,0,0);let g=A.dot(this)/I;return this.copy(A).multiplyScalar(g)}projectOnPlane(A){return Qs.copy(this).projectOnVector(A),this.sub(Qs)}reflect(A){return this.sub(Qs.copy(A).multiplyScalar(2*this.dot(A)))}angleTo(A){let I=Math.sqrt(this.lengthSq()*A.lengthSq());if(I===0)return Math.PI/2;let g=this.dot(A)/I;return Math.acos(II(g,-1,1))}distanceTo(A){return Math.sqrt(this.distanceToSquared(A))}distanceToSquared(A){let I=this.x-A.x,g=this.y-A.y,C=this.z-A.z;return I*I+g*g+C*C}manhattanDistanceTo(A){return Math.abs(this.x-A.x)+Math.abs(this.y-A.y)+Math.abs(this.z-A.z)}setFromSpherical(A){return this.setFromSphericalCoords(A.radius,A.phi,A.theta)}setFromSphericalCoords(A,I,g){let C=Math.sin(I)*A;return this.x=C*Math.sin(g),this.y=Math.cos(I)*A,this.z=C*Math.cos(g),this}setFromCylindrical(A){return this.setFromCylindricalCoords(A.radius,A.theta,A.y)}setFromCylindricalCoords(A,I,g){return this.x=A*Math.sin(I),this.y=g,this.z=A*Math.cos(I),this}setFromMatrixPosition(A){let I=A.elements;return this.x=I[12],this.y=I[13],this.z=I[14],this}setFromMatrixScale(A){let I=this.setFromMatrixColumn(A,0).length(),g=this.setFromMatrixColumn(A,1).length(),C=this.setFromMatrixColumn(A,2).length();return this.x=I,this.y=g,this.z=C,this}setFromMatrixColumn(A,I){return this.fromArray(A.elements,I*4)}setFromMatrix3Column(A,I){return this.fromArray(A.elements,I*3)}setFromEuler(A){return this.x=A._x,this.y=A._y,this.z=A._z,this}setFromColor(A){return this.x=A.r,this.y=A.g,this.z=A.b,this}equals(A){return A.x===this.x&&A.y===this.y&&A.z===this.z}fromArray(A,I=0){return this.x=A[I],this.y=A[I+1],this.z=A[I+2],this}toArray(A=[],I=0){return A[I]=this.x,A[I+1]=this.y,A[I+2]=this.z,A}fromBufferAttribute(A,I){return this.x=A.getX(I),this.y=A.getY(I),this.z=A.getZ(I),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let A=Math.random()*Math.PI*2,I=Math.random()*2-1,g=Math.sqrt(1-I*I);return this.x=g*Math.cos(A),this.y=I,this.z=g*Math.sin(A),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Qs=new f,BD=new MI,_A=class B{constructor(A,I,g,C,Q,i,E,o,t){B.prototype.isMatrix3=!0,this.elements=[1,0,0,0,1,0,0,0,1],A!==void 0&&this.set(A,I,g,C,Q,i,E,o,t)}set(A,I,g,C,Q,i,E,o,t){let e=this.elements;return e[0]=A,e[1]=C,e[2]=E,e[3]=I,e[4]=Q,e[5]=o,e[6]=g,e[7]=i,e[8]=t,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(A){let I=this.elements,g=A.elements;return I[0]=g[0],I[1]=g[1],I[2]=g[2],I[3]=g[3],I[4]=g[4],I[5]=g[5],I[6]=g[6],I[7]=g[7],I[8]=g[8],this}extractBasis(A,I,g){return A.setFromMatrix3Column(this,0),I.setFromMatrix3Column(this,1),g.setFromMatrix3Column(this,2),this}setFromMatrix4(A){let I=A.elements;return this.set(I[0],I[4],I[8],I[1],I[5],I[9],I[2],I[6],I[10]),this}multiply(A){return this.multiplyMatrices(this,A)}premultiply(A){return this.multiplyMatrices(A,this)}multiplyMatrices(A,I){let g=A.elements,C=I.elements,Q=this.elements,i=g[0],E=g[3],o=g[6],t=g[1],e=g[4],s=g[7],a=g[2],n=g[5],c=g[8],w=C[0],h=C[3],r=C[6],k=C[1],l=C[4],S=C[7],U=C[2],N=C[5],p=C[8];return Q[0]=i*w+E*k+o*U,Q[3]=i*h+E*l+o*N,Q[6]=i*r+E*S+o*p,Q[1]=t*w+e*k+s*U,Q[4]=t*h+e*l+s*N,Q[7]=t*r+e*S+s*p,Q[2]=a*w+n*k+c*U,Q[5]=a*h+n*l+c*N,Q[8]=a*r+n*S+c*p,this}multiplyScalar(A){let I=this.elements;return I[0]*=A,I[3]*=A,I[6]*=A,I[1]*=A,I[4]*=A,I[7]*=A,I[2]*=A,I[5]*=A,I[8]*=A,this}determinant(){let A=this.elements,I=A[0],g=A[1],C=A[2],Q=A[3],i=A[4],E=A[5],o=A[6],t=A[7],e=A[8];return I*i*e-I*E*t-g*Q*e+g*E*o+C*Q*t-C*i*o}invert(){let A=this.elements,I=A[0],g=A[1],C=A[2],Q=A[3],i=A[4],E=A[5],o=A[6],t=A[7],e=A[8],s=e*i-E*t,a=E*o-e*Q,n=t*Q-i*o,c=I*s+g*a+C*n;if(c===0)return this.set(0,0,0,0,0,0,0,0,0);let w=1/c;return A[0]=s*w,A[1]=(C*t-e*g)*w,A[2]=(E*g-C*i)*w,A[3]=a*w,A[4]=(e*I-C*o)*w,A[5]=(C*Q-E*I)*w,A[6]=n*w,A[7]=(g*o-t*I)*w,A[8]=(i*I-g*Q)*w,this}transpose(){let A,I=this.elements;return A=I[1],I[1]=I[3],I[3]=A,A=I[2],I[2]=I[6],I[6]=A,A=I[5],I[5]=I[7],I[7]=A,this}getNormalMatrix(A){return this.setFromMatrix4(A).invert().transpose()}transposeIntoArray(A){let I=this.elements;return A[0]=I[0],A[1]=I[3],A[2]=I[6],A[3]=I[1],A[4]=I[4],A[5]=I[7],A[6]=I[2],A[7]=I[5],A[8]=I[8],this}setUvTransform(A,I,g,C,Q,i,E){let o=Math.cos(Q),t=Math.sin(Q);return this.set(g*o,g*t,-g*(o*i+t*E)+i+A,-C*t,C*o,-C*(-t*i+o*E)+E+I,0,0,1),this}scale(A,I){return this.premultiply(is.makeScale(A,I)),this}rotate(A){return this.premultiply(is.makeRotation(-A)),this}translate(A,I){return this.premultiply(is.makeTranslation(A,I)),this}makeTranslation(A,I){return A.isVector2?this.set(1,0,A.x,0,1,A.y,0,0,1):this.set(1,0,A,0,1,I,0,0,1),this}makeRotation(A){let I=Math.cos(A),g=Math.sin(A);return this.set(I,-g,0,g,I,0,0,0,1),this}makeScale(A,I){return this.set(A,0,0,0,I,0,0,0,1),this}equals(A){let I=this.elements,g=A.elements;for(let C=0;C<9;C++)if(I[C]!==g[C])return!1;return!0}fromArray(A,I=0){for(let g=0;g<9;g++)this.elements[g]=A[g+I];return this}toArray(A=[],I=0){let g=this.elements;return A[I]=g[0],A[I+1]=g[1],A[I+2]=g[2],A[I+3]=g[3],A[I+4]=g[4],A[I+5]=g[5],A[I+6]=g[6],A[I+7]=g[7],A[I+8]=g[8],A}clone(){return new this.constructor().fromArray(this.elements)}},is=new _A;function Ba(B){for(let A=B.length-1;A>=0;--A)if(B[A]>=65535)return!0;return!1}function eQ(B){return document.createElementNS("http://www.w3.org/1999/xhtml",B)}function pr(){let B=eQ("canvas");return B.style.display="block",B}var QD={};function sQ(B){B in QD||(QD[B]=!0,console.warn(B))}function Rr(B,A,I){return new Promise(function(g,C){function Q(){switch(B.clientWaitSync(A,B.SYNC_FLUSH_COMMANDS_BIT,0)){case B.WAIT_FAILED:C();break;case B.TIMEOUT_EXPIRED:setTimeout(Q,I);break;default:g()}}setTimeout(Q,I)})}var iD=new _A().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),ED=new _A().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function wc(){let B={enabled:!0,workingColorSpace:Cg,spaces:{},convert:function(C,Q,i){return this.enabled===!1||Q===i||!Q||!i||(this.spaces[Q].transfer===rI&&(C.r=NC(C.r),C.g=NC(C.g),C.b=NC(C.b)),this.spaces[Q].primaries!==this.spaces[i].primaries&&(C.applyMatrix3(this.spaces[Q].toXYZ),C.applyMatrix3(this.spaces[i].fromXYZ)),this.spaces[i].transfer===rI&&(C.r=EQ(C.r),C.g=EQ(C.g),C.b=EQ(C.b))),C},workingToColorSpace:function(C,Q){return this.convert(C,this.workingColorSpace,Q)},colorSpaceToWorking:function(C,Q){return this.convert(C,Q,this.workingColorSpace)},getPrimaries:function(C){return this.spaces[C].primaries},getTransfer:function(C){return C===LC?Li:this.spaces[C].transfer},getToneMappingMode:function(C){return this.spaces[C].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(C,Q=this.workingColorSpace){return C.fromArray(this.spaces[Q].luminanceCoefficients)},define:function(C){Object.assign(this.spaces,C)},_getMatrix:function(C,Q,i){return C.copy(this.spaces[Q].toXYZ).multiply(this.spaces[i].fromXYZ)},_getDrawingBufferColorSpace:function(C){return this.spaces[C].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(C=this.workingColorSpace){return this.spaces[C].workingColorSpaceConfig.unpackColorSpace},fromWorkingColorSpace:function(C,Q){return sQ("THREE.ColorManagement: .fromWorkingColorSpace() has been renamed to .workingToColorSpace()."),B.workingToColorSpace(C,Q)},toWorkingColorSpace:function(C,Q){return sQ("THREE.ColorManagement: .toWorkingColorSpace() has been renamed to .colorSpaceToWorking()."),B.colorSpaceToWorking(C,Q)}},A=[.64,.33,.3,.6,.15,.06],I=[.2126,.7152,.0722],g=[.3127,.329];return B.define({[Cg]:{primaries:A,whitePoint:g,transfer:Li,toXYZ:iD,fromXYZ:ED,luminanceCoefficients:I,workingColorSpaceConfig:{unpackColorSpace:dI},outputColorSpaceConfig:{drawingBufferColorSpace:dI}},[dI]:{primaries:A,whitePoint:g,transfer:rI,toXYZ:iD,fromXYZ:ED,luminanceCoefficients:I,outputColorSpaceConfig:{drawingBufferColorSpace:dI}}}),B}var QI=wc();function NC(B){return B<.04045?B*.0773993808:Math.pow(B*.9478672986+.0521327014,2.4)}function EQ(B){return B<.0031308?B*12.92:1.055*Math.pow(B,.41666)-.055}var PB,Xo=class{static getDataURL(A,I="image/png"){if(/^data:/i.test(A.src)||typeof HTMLCanvasElement>"u")return A.src;let g;if(A instanceof HTMLCanvasElement)g=A;else{PB===void 0&&(PB=eQ("canvas")),PB.width=A.width,PB.height=A.height;let C=PB.getContext("2d");A instanceof ImageData?C.putImageData(A,0,0):C.drawImage(A,0,0,A.width,A.height),g=PB}return g.toDataURL(I)}static sRGBToLinear(A){if(typeof HTMLImageElement<"u"&&A instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&A instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&A instanceof ImageBitmap){let I=eQ("canvas");I.width=A.width,I.height=A.height;let g=I.getContext("2d");g.drawImage(A,0,0,A.width,A.height);let C=g.getImageData(0,0,A.width,A.height),Q=C.data;for(let i=0;i<Q.length;i++)Q[i]=NC(Q[i]/255)*255;return g.putImageData(C,0,0),I}else if(A.data){let I=A.data.slice(0);for(let g=0;g<I.length;g++)I instanceof Uint8Array||I instanceof Uint8ClampedArray?I[g]=Math.floor(NC(I[g]/255)*255):I[g]=NC(I[g]);return{data:I,width:A.width,height:A.height}}else return console.warn("THREE.ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),A}},Sc=0,aQ=class{constructor(A=null){this.isSource=!0,Object.defineProperty(this,"id",{value:Sc++}),this.uuid=jg(),this.data=A,this.dataReady=!0,this.version=0}getSize(A){let I=this.data;return typeof HTMLVideoElement<"u"&&I instanceof HTMLVideoElement?A.set(I.videoWidth,I.videoHeight,0):I instanceof VideoFrame?A.set(I.displayHeight,I.displayWidth,0):I!==null?A.set(I.width,I.height,I.depth||0):A.set(0,0,0),A}set needsUpdate(A){A===!0&&this.version++}toJSON(A){let I=A===void 0||typeof A=="string";if(!I&&A.images[this.uuid]!==void 0)return A.images[this.uuid];let g={uuid:this.uuid,url:""},C=this.data;if(C!==null){let Q;if(Array.isArray(C)){Q=[];for(let i=0,E=C.length;i<E;i++)C[i].isDataTexture?Q.push(Es(C[i].image)):Q.push(Es(C[i]))}else Q=Es(C);g.url=Q}return I||(A.images[this.uuid]=g),g}};function Es(B){return typeof HTMLImageElement<"u"&&B instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&B instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&B instanceof ImageBitmap?Xo.getDataURL(B):B.data?{data:Array.from(B.data),width:B.width,height:B.height,type:B.data.constructor.name}:(console.warn("THREE.Texture: Unable to serialize Texture."),{})}var lc=0,os=new f,ZI=class B extends BC{constructor(A=B.DEFAULT_IMAGE,I=B.DEFAULT_MAPPING,g=gC,C=gC,Q=eg,i=Xg,E=Ng,o=zg,t=B.DEFAULT_ANISOTROPY,e=LC){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:lc++}),this.uuid=jg(),this.name="",this.source=new aQ(A),this.mipmaps=[],this.mapping=I,this.channel=0,this.wrapS=g,this.wrapT=C,this.magFilter=Q,this.minFilter=i,this.anisotropy=t,this.format=E,this.internalFormat=null,this.type=o,this.offset=new WA(0,0),this.repeat=new WA(1,1),this.center=new WA(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new _A,this.generateMipmaps=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=e,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(A&&A.depth&&A.depth>1),this.pmremVersion=0}get width(){return this.source.getSize(os).x}get height(){return this.source.getSize(os).y}get depth(){return this.source.getSize(os).z}get image(){return this.source.data}set image(A=null){this.source.data=A}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(A,I){this.updateRanges.push({start:A,count:I})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(A){return this.name=A.name,this.source=A.source,this.mipmaps=A.mipmaps.slice(0),this.mapping=A.mapping,this.channel=A.channel,this.wrapS=A.wrapS,this.wrapT=A.wrapT,this.magFilter=A.magFilter,this.minFilter=A.minFilter,this.anisotropy=A.anisotropy,this.format=A.format,this.internalFormat=A.internalFormat,this.type=A.type,this.offset.copy(A.offset),this.repeat.copy(A.repeat),this.center.copy(A.center),this.rotation=A.rotation,this.matrixAutoUpdate=A.matrixAutoUpdate,this.matrix.copy(A.matrix),this.generateMipmaps=A.generateMipmaps,this.premultiplyAlpha=A.premultiplyAlpha,this.flipY=A.flipY,this.unpackAlignment=A.unpackAlignment,this.colorSpace=A.colorSpace,this.renderTarget=A.renderTarget,this.isRenderTargetTexture=A.isRenderTargetTexture,this.isArrayTexture=A.isArrayTexture,this.userData=JSON.parse(JSON.stringify(A.userData)),this.needsUpdate=!0,this}setValues(A){for(let I in A){let g=A[I];if(g===void 0){console.warn(`THREE.Texture.setValues(): parameter '${I}' has value of undefined.`);continue}let C=this[I];if(C===void 0){console.warn(`THREE.Texture.setValues(): property '${I}' does not exist.`);continue}C&&g&&C.isVector2&&g.isVector2||C&&g&&C.isVector3&&g.isVector3||C&&g&&C.isMatrix3&&g.isMatrix3?C.copy(g):this[I]=g}}toJSON(A){let I=A===void 0||typeof A=="string";if(!I&&A.textures[this.uuid]!==void 0)return A.textures[this.uuid];let g={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(A).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(g.userData=this.userData),I||(A.textures[this.uuid]=g),g}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(A){if(this.mapping!==Zs)return A;if(A.applyMatrix3(this.matrix),A.x<0||A.x>1)switch(this.wrapS){case WC:A.x=A.x-Math.floor(A.x);break;case gC:A.x=A.x<0?0:1;break;case oQ:Math.abs(Math.floor(A.x)%2)===1?A.x=Math.ceil(A.x)-A.x:A.x=A.x-Math.floor(A.x);break}if(A.y<0||A.y>1)switch(this.wrapT){case WC:A.y=A.y-Math.floor(A.y);break;case gC:A.y=A.y<0?0:1;break;case oQ:Math.abs(Math.floor(A.y)%2)===1?A.y=Math.ceil(A.y)-A.y:A.y=A.y-Math.floor(A.y);break}return this.flipY&&(A.y=1-A.y),A}set needsUpdate(A){A===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(A){A===!0&&this.pmremVersion++}};ZI.DEFAULT_IMAGE=null;ZI.DEFAULT_MAPPING=Zs;ZI.DEFAULT_ANISOTROPY=1;var tI=class B{constructor(A=0,I=0,g=0,C=1){B.prototype.isVector4=!0,this.x=A,this.y=I,this.z=g,this.w=C}get width(){return this.z}set width(A){this.z=A}get height(){return this.w}set height(A){this.w=A}set(A,I,g,C){return this.x=A,this.y=I,this.z=g,this.w=C,this}setScalar(A){return this.x=A,this.y=A,this.z=A,this.w=A,this}setX(A){return this.x=A,this}setY(A){return this.y=A,this}setZ(A){return this.z=A,this}setW(A){return this.w=A,this}setComponent(A,I){switch(A){case 0:this.x=I;break;case 1:this.y=I;break;case 2:this.z=I;break;case 3:this.w=I;break;default:throw new Error("index is out of range: "+A)}return this}getComponent(A){switch(A){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("index is out of range: "+A)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(A){return this.x=A.x,this.y=A.y,this.z=A.z,this.w=A.w!==void 0?A.w:1,this}add(A){return this.x+=A.x,this.y+=A.y,this.z+=A.z,this.w+=A.w,this}addScalar(A){return this.x+=A,this.y+=A,this.z+=A,this.w+=A,this}addVectors(A,I){return this.x=A.x+I.x,this.y=A.y+I.y,this.z=A.z+I.z,this.w=A.w+I.w,this}addScaledVector(A,I){return this.x+=A.x*I,this.y+=A.y*I,this.z+=A.z*I,this.w+=A.w*I,this}sub(A){return this.x-=A.x,this.y-=A.y,this.z-=A.z,this.w-=A.w,this}subScalar(A){return this.x-=A,this.y-=A,this.z-=A,this.w-=A,this}subVectors(A,I){return this.x=A.x-I.x,this.y=A.y-I.y,this.z=A.z-I.z,this.w=A.w-I.w,this}multiply(A){return this.x*=A.x,this.y*=A.y,this.z*=A.z,this.w*=A.w,this}multiplyScalar(A){return this.x*=A,this.y*=A,this.z*=A,this.w*=A,this}applyMatrix4(A){let I=this.x,g=this.y,C=this.z,Q=this.w,i=A.elements;return this.x=i[0]*I+i[4]*g+i[8]*C+i[12]*Q,this.y=i[1]*I+i[5]*g+i[9]*C+i[13]*Q,this.z=i[2]*I+i[6]*g+i[10]*C+i[14]*Q,this.w=i[3]*I+i[7]*g+i[11]*C+i[15]*Q,this}divide(A){return this.x/=A.x,this.y/=A.y,this.z/=A.z,this.w/=A.w,this}divideScalar(A){return this.multiplyScalar(1/A)}setAxisAngleFromQuaternion(A){this.w=2*Math.acos(A.w);let I=Math.sqrt(1-A.w*A.w);return I<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=A.x/I,this.y=A.y/I,this.z=A.z/I),this}setAxisAngleFromRotationMatrix(A){let I,g,C,Q,o=A.elements,t=o[0],e=o[4],s=o[8],a=o[1],n=o[5],c=o[9],w=o[2],h=o[6],r=o[10];if(Math.abs(e-a)<.01&&Math.abs(s-w)<.01&&Math.abs(c-h)<.01){if(Math.abs(e+a)<.1&&Math.abs(s+w)<.1&&Math.abs(c+h)<.1&&Math.abs(t+n+r-3)<.1)return this.set(1,0,0,0),this;I=Math.PI;let l=(t+1)/2,S=(n+1)/2,U=(r+1)/2,N=(e+a)/4,p=(s+w)/4,d=(c+h)/4;return l>S&&l>U?l<.01?(g=0,C=.707106781,Q=.707106781):(g=Math.sqrt(l),C=N/g,Q=p/g):S>U?S<.01?(g=.707106781,C=0,Q=.707106781):(C=Math.sqrt(S),g=N/C,Q=d/C):U<.01?(g=.707106781,C=.707106781,Q=0):(Q=Math.sqrt(U),g=p/Q,C=d/Q),this.set(g,C,Q,I),this}let k=Math.sqrt((h-c)*(h-c)+(s-w)*(s-w)+(a-e)*(a-e));return Math.abs(k)<.001&&(k=1),this.x=(h-c)/k,this.y=(s-w)/k,this.z=(a-e)/k,this.w=Math.acos((t+n+r-1)/2),this}setFromMatrixPosition(A){let I=A.elements;return this.x=I[12],this.y=I[13],this.z=I[14],this.w=I[15],this}min(A){return this.x=Math.min(this.x,A.x),this.y=Math.min(this.y,A.y),this.z=Math.min(this.z,A.z),this.w=Math.min(this.w,A.w),this}max(A){return this.x=Math.max(this.x,A.x),this.y=Math.max(this.y,A.y),this.z=Math.max(this.z,A.z),this.w=Math.max(this.w,A.w),this}clamp(A,I){return this.x=II(this.x,A.x,I.x),this.y=II(this.y,A.y,I.y),this.z=II(this.z,A.z,I.z),this.w=II(this.w,A.w,I.w),this}clampScalar(A,I){return this.x=II(this.x,A,I),this.y=II(this.y,A,I),this.z=II(this.z,A,I),this.w=II(this.w,A,I),this}clampLength(A,I){let g=this.length();return this.divideScalar(g||1).multiplyScalar(II(g,A,I))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(A){return this.x*A.x+this.y*A.y+this.z*A.z+this.w*A.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(A){return this.normalize().multiplyScalar(A)}lerp(A,I){return this.x+=(A.x-this.x)*I,this.y+=(A.y-this.y)*I,this.z+=(A.z-this.z)*I,this.w+=(A.w-this.w)*I,this}lerpVectors(A,I,g){return this.x=A.x+(I.x-A.x)*g,this.y=A.y+(I.y-A.y)*g,this.z=A.z+(I.z-A.z)*g,this.w=A.w+(I.w-A.w)*g,this}equals(A){return A.x===this.x&&A.y===this.y&&A.z===this.z&&A.w===this.w}fromArray(A,I=0){return this.x=A[I],this.y=A[I+1],this.z=A[I+2],this.w=A[I+3],this}toArray(A=[],I=0){return A[I]=this.x,A[I+1]=this.y,A[I+2]=this.z,A[I+3]=this.w,A}fromBufferAttribute(A,I){return this.x=A.getX(I),this.y=A.getY(I),this.z=A.getZ(I),this.w=A.getW(I),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},zo=class extends BC{constructor(A=1,I=1,g={}){super(),g=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:eg,depthBuffer:!0,stencilBuffer:!1,resolveDepthBuffer:!0,resolveStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1},g),this.isRenderTarget=!0,this.width=A,this.height=I,this.depth=g.depth,this.scissor=new tI(0,0,A,I),this.scissorTest=!1,this.viewport=new tI(0,0,A,I);let C={width:A,height:I,depth:g.depth},Q=new ZI(C);this.textures=[];let i=g.count;for(let E=0;E<i;E++)this.textures[E]=Q.clone(),this.textures[E].isRenderTargetTexture=!0,this.textures[E].renderTarget=this;this._setTextureOptions(g),this.depthBuffer=g.depthBuffer,this.stencilBuffer=g.stencilBuffer,this.resolveDepthBuffer=g.resolveDepthBuffer,this.resolveStencilBuffer=g.resolveStencilBuffer,this._depthTexture=null,this.depthTexture=g.depthTexture,this.samples=g.samples,this.multiview=g.multiview}_setTextureOptions(A={}){let I={minFilter:eg,generateMipmaps:!1,flipY:!1,internalFormat:null};A.mapping!==void 0&&(I.mapping=A.mapping),A.wrapS!==void 0&&(I.wrapS=A.wrapS),A.wrapT!==void 0&&(I.wrapT=A.wrapT),A.wrapR!==void 0&&(I.wrapR=A.wrapR),A.magFilter!==void 0&&(I.magFilter=A.magFilter),A.minFilter!==void 0&&(I.minFilter=A.minFilter),A.format!==void 0&&(I.format=A.format),A.type!==void 0&&(I.type=A.type),A.anisotropy!==void 0&&(I.anisotropy=A.anisotropy),A.colorSpace!==void 0&&(I.colorSpace=A.colorSpace),A.flipY!==void 0&&(I.flipY=A.flipY),A.generateMipmaps!==void 0&&(I.generateMipmaps=A.generateMipmaps),A.internalFormat!==void 0&&(I.internalFormat=A.internalFormat);for(let g=0;g<this.textures.length;g++)this.textures[g].setValues(I)}get texture(){return this.textures[0]}set texture(A){this.textures[0]=A}set depthTexture(A){this._depthTexture!==null&&(this._depthTexture.renderTarget=null),A!==null&&(A.renderTarget=this),this._depthTexture=A}get depthTexture(){return this._depthTexture}setSize(A,I,g=1){if(this.width!==A||this.height!==I||this.depth!==g){this.width=A,this.height=I,this.depth=g;for(let C=0,Q=this.textures.length;C<Q;C++)this.textures[C].image.width=A,this.textures[C].image.height=I,this.textures[C].image.depth=g,this.textures[C].isArrayTexture=this.textures[C].image.depth>1;this.dispose()}this.viewport.set(0,0,A,I),this.scissor.set(0,0,A,I)}clone(){return new this.constructor().copy(this)}copy(A){this.width=A.width,this.height=A.height,this.depth=A.depth,this.scissor.copy(A.scissor),this.scissorTest=A.scissorTest,this.viewport.copy(A.viewport),this.textures.length=0;for(let I=0,g=A.textures.length;I<g;I++){this.textures[I]=A.textures[I].clone(),this.textures[I].isRenderTargetTexture=!0,this.textures[I].renderTarget=this;let C=Object.assign({},A.textures[I].image);this.textures[I].source=new aQ(C)}return this.depthBuffer=A.depthBuffer,this.stencilBuffer=A.stencilBuffer,this.resolveDepthBuffer=A.resolveDepthBuffer,this.resolveStencilBuffer=A.resolveStencilBuffer,A.depthTexture!==null&&(this.depthTexture=A.depthTexture.clone()),this.samples=A.samples,this}dispose(){this.dispatchEvent({type:"dispose"})}},fg=class extends zo{constructor(A=1,I=1,g={}){super(A,I,g),this.isWebGLRenderTarget=!0}},Hi=class extends ZI{constructor(A=null,I=1,g=1,C=1){super(null),this.isDataArrayTexture=!0,this.image={data:A,width:I,height:g,depth:C},this.magFilter=gg,this.minFilter=gg,this.wrapR=gC,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}addLayerUpdate(A){this.layerUpdates.add(A)}clearLayerUpdates(){this.layerUpdates.clear()}};var $o=class extends ZI{constructor(A=null,I=1,g=1,C=1){super(null),this.isData3DTexture=!0,this.image={data:A,width:I,height:g,depth:C},this.magFilter=gg,this.minFilter=gg,this.wrapR=gC,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var sg=class{constructor(A=new f(1/0,1/0,1/0),I=new f(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=A,this.max=I}set(A,I){return this.min.copy(A),this.max.copy(I),this}setFromArray(A){this.makeEmpty();for(let I=0,g=A.length;I<g;I+=3)this.expandByPoint(_g.fromArray(A,I));return this}setFromBufferAttribute(A){this.makeEmpty();for(let I=0,g=A.count;I<g;I++)this.expandByPoint(_g.fromBufferAttribute(A,I));return this}setFromPoints(A){this.makeEmpty();for(let I=0,g=A.length;I<g;I++)this.expandByPoint(A[I]);return this}setFromCenterAndSize(A,I){let g=_g.copy(I).multiplyScalar(.5);return this.min.copy(A).sub(g),this.max.copy(A).add(g),this}setFromObject(A,I=!1){return this.makeEmpty(),this.expandByObject(A,I)}clone(){return new this.constructor().copy(this)}copy(A){return this.min.copy(A.min),this.max.copy(A.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(A){return this.isEmpty()?A.set(0,0,0):A.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(A){return this.isEmpty()?A.set(0,0,0):A.subVectors(this.max,this.min)}expandByPoint(A){return this.min.min(A),this.max.max(A),this}expandByVector(A){return this.min.sub(A),this.max.add(A),this}expandByScalar(A){return this.min.addScalar(-A),this.max.addScalar(A),this}expandByObject(A,I=!1){A.updateWorldMatrix(!1,!1);let g=A.geometry;if(g!==void 0){let Q=g.getAttribute("position");if(I===!0&&Q!==void 0&&A.isInstancedMesh!==!0)for(let i=0,E=Q.count;i<E;i++)A.isMesh===!0?A.getVertexPosition(i,_g):_g.fromBufferAttribute(Q,i),_g.applyMatrix4(A.matrixWorld),this.expandByPoint(_g);else A.boundingBox!==void 0?(A.boundingBox===null&&A.computeBoundingBox(),Go.copy(A.boundingBox)):(g.boundingBox===null&&g.computeBoundingBox(),Go.copy(g.boundingBox)),Go.applyMatrix4(A.matrixWorld),this.union(Go)}let C=A.children;for(let Q=0,i=C.length;Q<i;Q++)this.expandByObject(C[Q],I);return this}containsPoint(A){return A.x>=this.min.x&&A.x<=this.max.x&&A.y>=this.min.y&&A.y<=this.max.y&&A.z>=this.min.z&&A.z<=this.max.z}containsBox(A){return this.min.x<=A.min.x&&A.max.x<=this.max.x&&this.min.y<=A.min.y&&A.max.y<=this.max.y&&this.min.z<=A.min.z&&A.max.z<=this.max.z}getParameter(A,I){return I.set((A.x-this.min.x)/(this.max.x-this.min.x),(A.y-this.min.y)/(this.max.y-this.min.y),(A.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(A){return A.max.x>=this.min.x&&A.min.x<=this.max.x&&A.max.y>=this.min.y&&A.min.y<=this.max.y&&A.max.z>=this.min.z&&A.min.z<=this.max.z}intersectsSphere(A){return this.clampPoint(A.center,_g),_g.distanceToSquared(A.center)<=A.radius*A.radius}intersectsPlane(A){let I,g;return A.normal.x>0?(I=A.normal.x*this.min.x,g=A.normal.x*this.max.x):(I=A.normal.x*this.max.x,g=A.normal.x*this.min.x),A.normal.y>0?(I+=A.normal.y*this.min.y,g+=A.normal.y*this.max.y):(I+=A.normal.y*this.max.y,g+=A.normal.y*this.min.y),A.normal.z>0?(I+=A.normal.z*this.min.z,g+=A.normal.z*this.max.z):(I+=A.normal.z*this.max.z,g+=A.normal.z*this.min.z),I<=-A.constant&&g>=-A.constant}intersectsTriangle(A){if(this.isEmpty())return!1;this.getCenter(Ui),ko.subVectors(this.max,Ui),WB.subVectors(A.a,Ui),jB.subVectors(A.b,Ui),VB.subVectors(A.c,Ui),TC.subVectors(jB,WB),xC.subVectors(VB,jB),tB.subVectors(WB,VB);let I=[0,-TC.z,TC.y,0,-xC.z,xC.y,0,-tB.z,tB.y,TC.z,0,-TC.x,xC.z,0,-xC.x,tB.z,0,-tB.x,-TC.y,TC.x,0,-xC.y,xC.x,0,-tB.y,tB.x,0];return!ts(I,WB,jB,VB,ko)||(I=[1,0,0,0,1,0,0,0,1],!ts(I,WB,jB,VB,ko))?!1:(Mo.crossVectors(TC,xC),I=[Mo.x,Mo.y,Mo.z],ts(I,WB,jB,VB,ko))}clampPoint(A,I){return I.copy(A).clamp(this.min,this.max)}distanceToPoint(A){return this.clampPoint(A,_g).distanceTo(A)}getBoundingSphere(A){return this.isEmpty()?A.makeEmpty():(this.getCenter(A.center),A.radius=this.getSize(_g).length()*.5),A}intersect(A){return this.min.max(A.min),this.max.min(A.max),this.isEmpty()&&this.makeEmpty(),this}union(A){return this.min.min(A.min),this.max.max(A.max),this}applyMatrix4(A){return this.isEmpty()?this:(yC[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(A),yC[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(A),yC[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(A),yC[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(A),yC[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(A),yC[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(A),yC[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(A),yC[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(A),this.setFromPoints(yC),this)}translate(A){return this.min.add(A),this.max.add(A),this}equals(A){return A.min.equals(this.min)&&A.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(A){return this.min.fromArray(A.min),this.max.fromArray(A.max),this}},yC=[new f,new f,new f,new f,new f,new f,new f,new f],_g=new f,Go=new sg,WB=new f,jB=new f,VB=new f,TC=new f,xC=new f,tB=new f,Ui=new f,ko=new f,Mo=new f,eB=new f;function ts(B,A,I,g,C){for(let Q=0,i=B.length-3;Q<=i;Q+=3){eB.fromArray(B,Q);let E=C.x*Math.abs(eB.x)+C.y*Math.abs(eB.y)+C.z*Math.abs(eB.z),o=A.dot(eB),t=I.dot(eB),e=g.dot(eB);if(Math.max(-Math.max(o,t,e),Math.min(o,t,e))>E)return!1}return!0}var yc=new sg,Ni=new f,es=new f,Dg=class{constructor(A=new f,I=-1){this.isSphere=!0,this.center=A,this.radius=I}set(A,I){return this.center.copy(A),this.radius=I,this}setFromPoints(A,I){let g=this.center;I!==void 0?g.copy(I):yc.setFromPoints(A).getCenter(g);let C=0;for(let Q=0,i=A.length;Q<i;Q++)C=Math.max(C,g.distanceToSquared(A[Q]));return this.radius=Math.sqrt(C),this}copy(A){return this.center.copy(A.center),this.radius=A.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(A){return A.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(A){return A.distanceTo(this.center)-this.radius}intersectsSphere(A){let I=this.radius+A.radius;return A.center.distanceToSquared(this.center)<=I*I}intersectsBox(A){return A.intersectsSphere(this)}intersectsPlane(A){return Math.abs(A.distanceToPoint(this.center))<=this.radius}clampPoint(A,I){let g=this.center.distanceToSquared(A);return I.copy(A),g>this.radius*this.radius&&(I.sub(this.center).normalize(),I.multiplyScalar(this.radius).add(this.center)),I}getBoundingBox(A){return this.isEmpty()?(A.makeEmpty(),A):(A.set(this.center,this.center),A.expandByScalar(this.radius),A)}applyMatrix4(A){return this.center.applyMatrix4(A),this.radius=this.radius*A.getMaxScaleOnAxis(),this}translate(A){return this.center.add(A),this}expandByPoint(A){if(this.isEmpty())return this.center.copy(A),this.radius=0,this;Ni.subVectors(A,this.center);let I=Ni.lengthSq();if(I>this.radius*this.radius){let g=Math.sqrt(I),C=(g-this.radius)*.5;this.center.addScaledVector(Ni,C/g),this.radius+=C}return this}union(A){return A.isEmpty()?this:this.isEmpty()?(this.copy(A),this):(this.center.equals(A.center)===!0?this.radius=Math.max(this.radius,A.radius):(es.subVectors(A.center,this.center).setLength(A.radius),this.expandByPoint(Ni.copy(A.center).add(es)),this.expandByPoint(Ni.copy(A.center).sub(es))),this)}equals(A){return A.center.equals(this.center)&&A.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(A){return this.radius=A.radius,this.center.fromArray(A.center),this}},GC=new f,ss=new f,Ko=new f,bC=new f,as=new f,Uo=new f,ns=new f,yB=class{constructor(A=new f,I=new f(0,0,-1)){this.origin=A,this.direction=I}set(A,I){return this.origin.copy(A),this.direction.copy(I),this}copy(A){return this.origin.copy(A.origin),this.direction.copy(A.direction),this}at(A,I){return I.copy(this.origin).addScaledVector(this.direction,A)}lookAt(A){return this.direction.copy(A).sub(this.origin).normalize(),this}recast(A){return this.origin.copy(this.at(A,GC)),this}closestPointToPoint(A,I){I.subVectors(A,this.origin);let g=I.dot(this.direction);return g<0?I.copy(this.origin):I.copy(this.origin).addScaledVector(this.direction,g)}distanceToPoint(A){return Math.sqrt(this.distanceSqToPoint(A))}distanceSqToPoint(A){let I=GC.subVectors(A,this.origin).dot(this.direction);return I<0?this.origin.distanceToSquared(A):(GC.copy(this.origin).addScaledVector(this.direction,I),GC.distanceToSquared(A))}distanceSqToSegment(A,I,g,C){ss.copy(A).add(I).multiplyScalar(.5),Ko.copy(I).sub(A).normalize(),bC.copy(this.origin).sub(ss);let Q=A.distanceTo(I)*.5,i=-this.direction.dot(Ko),E=bC.dot(this.direction),o=-bC.dot(Ko),t=bC.lengthSq(),e=Math.abs(1-i*i),s,a,n,c;if(e>0)if(s=i*o-E,a=i*E-o,c=Q*e,s>=0)if(a>=-c)if(a<=c){let w=1/e;s*=w,a*=w,n=s*(s+i*a+2*E)+a*(i*s+a+2*o)+t}else a=Q,s=Math.max(0,-(i*a+E)),n=-s*s+a*(a+2*o)+t;else a=-Q,s=Math.max(0,-(i*a+E)),n=-s*s+a*(a+2*o)+t;else a<=-c?(s=Math.max(0,-(-i*Q+E)),a=s>0?-Q:Math.min(Math.max(-Q,-o),Q),n=-s*s+a*(a+2*o)+t):a<=c?(s=0,a=Math.min(Math.max(-Q,-o),Q),n=a*(a+2*o)+t):(s=Math.max(0,-(i*Q+E)),a=s>0?Q:Math.min(Math.max(-Q,-o),Q),n=-s*s+a*(a+2*o)+t);else a=i>0?-Q:Q,s=Math.max(0,-(i*a+E)),n=-s*s+a*(a+2*o)+t;return g&&g.copy(this.origin).addScaledVector(this.direction,s),C&&C.copy(ss).addScaledVector(Ko,a),n}intersectSphere(A,I){GC.subVectors(A.center,this.origin);let g=GC.dot(this.direction),C=GC.dot(GC)-g*g,Q=A.radius*A.radius;if(C>Q)return null;let i=Math.sqrt(Q-C),E=g-i,o=g+i;return o<0?null:E<0?this.at(o,I):this.at(E,I)}intersectsSphere(A){return A.radius<0?!1:this.distanceSqToPoint(A.center)<=A.radius*A.radius}distanceToPlane(A){let I=A.normal.dot(this.direction);if(I===0)return A.distanceToPoint(this.origin)===0?0:null;let g=-(this.origin.dot(A.normal)+A.constant)/I;return g>=0?g:null}intersectPlane(A,I){let g=this.distanceToPlane(A);return g===null?null:this.at(g,I)}intersectsPlane(A){let I=A.distanceToPoint(this.origin);return I===0||A.normal.dot(this.direction)*I<0}intersectBox(A,I){let g,C,Q,i,E,o,t=1/this.direction.x,e=1/this.direction.y,s=1/this.direction.z,a=this.origin;return t>=0?(g=(A.min.x-a.x)*t,C=(A.max.x-a.x)*t):(g=(A.max.x-a.x)*t,C=(A.min.x-a.x)*t),e>=0?(Q=(A.min.y-a.y)*e,i=(A.max.y-a.y)*e):(Q=(A.max.y-a.y)*e,i=(A.min.y-a.y)*e),g>i||Q>C||((Q>g||isNaN(g))&&(g=Q),(i<C||isNaN(C))&&(C=i),s>=0?(E=(A.min.z-a.z)*s,o=(A.max.z-a.z)*s):(E=(A.max.z-a.z)*s,o=(A.min.z-a.z)*s),g>o||E>C)||((E>g||g!==g)&&(g=E),(o<C||C!==C)&&(C=o),C<0)?null:this.at(g>=0?g:C,I)}intersectsBox(A){return this.intersectBox(A,GC)!==null}intersectTriangle(A,I,g,C,Q){as.subVectors(I,A),Uo.subVectors(g,A),ns.crossVectors(as,Uo);let i=this.direction.dot(ns),E;if(i>0){if(C)return null;E=1}else if(i<0)E=-1,i=-i;else return null;bC.subVectors(this.origin,A);let o=E*this.direction.dot(Uo.crossVectors(bC,Uo));if(o<0)return null;let t=E*this.direction.dot(as.cross(bC));if(t<0||o+t>i)return null;let e=-E*bC.dot(ns);return e<0?null:this.at(e/i,Q)}applyMatrix4(A){return this.origin.applyMatrix4(A),this.direction.transformDirection(A),this}equals(A){return A.origin.equals(this.origin)&&A.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},YA=class B{constructor(A,I,g,C,Q,i,E,o,t,e,s,a,n,c,w,h){B.prototype.isMatrix4=!0,this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],A!==void 0&&this.set(A,I,g,C,Q,i,E,o,t,e,s,a,n,c,w,h)}set(A,I,g,C,Q,i,E,o,t,e,s,a,n,c,w,h){let r=this.elements;return r[0]=A,r[4]=I,r[8]=g,r[12]=C,r[1]=Q,r[5]=i,r[9]=E,r[13]=o,r[2]=t,r[6]=e,r[10]=s,r[14]=a,r[3]=n,r[7]=c,r[11]=w,r[15]=h,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new B().fromArray(this.elements)}copy(A){let I=this.elements,g=A.elements;return I[0]=g[0],I[1]=g[1],I[2]=g[2],I[3]=g[3],I[4]=g[4],I[5]=g[5],I[6]=g[6],I[7]=g[7],I[8]=g[8],I[9]=g[9],I[10]=g[10],I[11]=g[11],I[12]=g[12],I[13]=g[13],I[14]=g[14],I[15]=g[15],this}copyPosition(A){let I=this.elements,g=A.elements;return I[12]=g[12],I[13]=g[13],I[14]=g[14],this}setFromMatrix3(A){let I=A.elements;return this.set(I[0],I[3],I[6],0,I[1],I[4],I[7],0,I[2],I[5],I[8],0,0,0,0,1),this}extractBasis(A,I,g){return A.setFromMatrixColumn(this,0),I.setFromMatrixColumn(this,1),g.setFromMatrixColumn(this,2),this}makeBasis(A,I,g){return this.set(A.x,I.x,g.x,0,A.y,I.y,g.y,0,A.z,I.z,g.z,0,0,0,0,1),this}extractRotation(A){let I=this.elements,g=A.elements,C=1/XB.setFromMatrixColumn(A,0).length(),Q=1/XB.setFromMatrixColumn(A,1).length(),i=1/XB.setFromMatrixColumn(A,2).length();return I[0]=g[0]*C,I[1]=g[1]*C,I[2]=g[2]*C,I[3]=0,I[4]=g[4]*Q,I[5]=g[5]*Q,I[6]=g[6]*Q,I[7]=0,I[8]=g[8]*i,I[9]=g[9]*i,I[10]=g[10]*i,I[11]=0,I[12]=0,I[13]=0,I[14]=0,I[15]=1,this}makeRotationFromEuler(A){let I=this.elements,g=A.x,C=A.y,Q=A.z,i=Math.cos(g),E=Math.sin(g),o=Math.cos(C),t=Math.sin(C),e=Math.cos(Q),s=Math.sin(Q);if(A.order==="XYZ"){let a=i*e,n=i*s,c=E*e,w=E*s;I[0]=o*e,I[4]=-o*s,I[8]=t,I[1]=n+c*t,I[5]=a-w*t,I[9]=-E*o,I[2]=w-a*t,I[6]=c+n*t,I[10]=i*o}else if(A.order==="YXZ"){let a=o*e,n=o*s,c=t*e,w=t*s;I[0]=a+w*E,I[4]=c*E-n,I[8]=i*t,I[1]=i*s,I[5]=i*e,I[9]=-E,I[2]=n*E-c,I[6]=w+a*E,I[10]=i*o}else if(A.order==="ZXY"){let a=o*e,n=o*s,c=t*e,w=t*s;I[0]=a-w*E,I[4]=-i*s,I[8]=c+n*E,I[1]=n+c*E,I[5]=i*e,I[9]=w-a*E,I[2]=-i*t,I[6]=E,I[10]=i*o}else if(A.order==="ZYX"){let a=i*e,n=i*s,c=E*e,w=E*s;I[0]=o*e,I[4]=c*t-n,I[8]=a*t+w,I[1]=o*s,I[5]=w*t+a,I[9]=n*t-c,I[2]=-t,I[6]=E*o,I[10]=i*o}else if(A.order==="YZX"){let a=i*o,n=i*t,c=E*o,w=E*t;I[0]=o*e,I[4]=w-a*s,I[8]=c*s+n,I[1]=s,I[5]=i*e,I[9]=-E*e,I[2]=-t*e,I[6]=n*s+c,I[10]=a-w*s}else if(A.order==="XZY"){let a=i*o,n=i*t,c=E*o,w=E*t;I[0]=o*e,I[4]=-s,I[8]=t*e,I[1]=a*s+w,I[5]=i*e,I[9]=n*s-c,I[2]=c*s-n,I[6]=E*e,I[10]=w*s+a}return I[3]=0,I[7]=0,I[11]=0,I[12]=0,I[13]=0,I[14]=0,I[15]=1,this}makeRotationFromQuaternion(A){return this.compose(Gc,A,kc)}lookAt(A,I,g){let C=this.elements;return Gg.subVectors(A,I),Gg.lengthSq()===0&&(Gg.z=1),Gg.normalize(),OC.crossVectors(g,Gg),OC.lengthSq()===0&&(Math.abs(g.z)===1?Gg.x+=1e-4:Gg.z+=1e-4,Gg.normalize(),OC.crossVectors(g,Gg)),OC.normalize(),No.crossVectors(Gg,OC),C[0]=OC.x,C[4]=No.x,C[8]=Gg.x,C[1]=OC.y,C[5]=No.y,C[9]=Gg.y,C[2]=OC.z,C[6]=No.z,C[10]=Gg.z,this}multiply(A){return this.multiplyMatrices(this,A)}premultiply(A){return this.multiplyMatrices(A,this)}multiplyMatrices(A,I){let g=A.elements,C=I.elements,Q=this.elements,i=g[0],E=g[4],o=g[8],t=g[12],e=g[1],s=g[5],a=g[9],n=g[13],c=g[2],w=g[6],h=g[10],r=g[14],k=g[3],l=g[7],S=g[11],U=g[15],N=C[0],p=C[4],d=C[8],M=C[12],G=C[1],u=C[5],m=C[9],O=C[13],v=C[2],X=C[6],j=C[10],iA=C[14],P=C[3],eA=C[7],wA=C[11],FA=C[15];return Q[0]=i*N+E*G+o*v+t*P,Q[4]=i*p+E*u+o*X+t*eA,Q[8]=i*d+E*m+o*j+t*wA,Q[12]=i*M+E*O+o*iA+t*FA,Q[1]=e*N+s*G+a*v+n*P,Q[5]=e*p+s*u+a*X+n*eA,Q[9]=e*d+s*m+a*j+n*wA,Q[13]=e*M+s*O+a*iA+n*FA,Q[2]=c*N+w*G+h*v+r*P,Q[6]=c*p+w*u+h*X+r*eA,Q[10]=c*d+w*m+h*j+r*wA,Q[14]=c*M+w*O+h*iA+r*FA,Q[3]=k*N+l*G+S*v+U*P,Q[7]=k*p+l*u+S*X+U*eA,Q[11]=k*d+l*m+S*j+U*wA,Q[15]=k*M+l*O+S*iA+U*FA,this}multiplyScalar(A){let I=this.elements;return I[0]*=A,I[4]*=A,I[8]*=A,I[12]*=A,I[1]*=A,I[5]*=A,I[9]*=A,I[13]*=A,I[2]*=A,I[6]*=A,I[10]*=A,I[14]*=A,I[3]*=A,I[7]*=A,I[11]*=A,I[15]*=A,this}determinant(){let A=this.elements,I=A[0],g=A[4],C=A[8],Q=A[12],i=A[1],E=A[5],o=A[9],t=A[13],e=A[2],s=A[6],a=A[10],n=A[14],c=A[3],w=A[7],h=A[11],r=A[15];return c*(+Q*o*s-C*t*s-Q*E*a+g*t*a+C*E*n-g*o*n)+w*(+I*o*n-I*t*a+Q*i*a-C*i*n+C*t*e-Q*o*e)+h*(+I*t*s-I*E*n-Q*i*s+g*i*n+Q*E*e-g*t*e)+r*(-C*E*e-I*o*s+I*E*a+C*i*s-g*i*a+g*o*e)}transpose(){let A=this.elements,I;return I=A[1],A[1]=A[4],A[4]=I,I=A[2],A[2]=A[8],A[8]=I,I=A[6],A[6]=A[9],A[9]=I,I=A[3],A[3]=A[12],A[12]=I,I=A[7],A[7]=A[13],A[13]=I,I=A[11],A[11]=A[14],A[14]=I,this}setPosition(A,I,g){let C=this.elements;return A.isVector3?(C[12]=A.x,C[13]=A.y,C[14]=A.z):(C[12]=A,C[13]=I,C[14]=g),this}invert(){let A=this.elements,I=A[0],g=A[1],C=A[2],Q=A[3],i=A[4],E=A[5],o=A[6],t=A[7],e=A[8],s=A[9],a=A[10],n=A[11],c=A[12],w=A[13],h=A[14],r=A[15],k=s*h*t-w*a*t+w*o*n-E*h*n-s*o*r+E*a*r,l=c*a*t-e*h*t-c*o*n+i*h*n+e*o*r-i*a*r,S=e*w*t-c*s*t+c*E*n-i*w*n-e*E*r+i*s*r,U=c*s*o-e*w*o-c*E*a+i*w*a+e*E*h-i*s*h,N=I*k+g*l+C*S+Q*U;if(N===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let p=1/N;return A[0]=k*p,A[1]=(w*a*Q-s*h*Q-w*C*n+g*h*n+s*C*r-g*a*r)*p,A[2]=(E*h*Q-w*o*Q+w*C*t-g*h*t-E*C*r+g*o*r)*p,A[3]=(s*o*Q-E*a*Q-s*C*t+g*a*t+E*C*n-g*o*n)*p,A[4]=l*p,A[5]=(e*h*Q-c*a*Q+c*C*n-I*h*n-e*C*r+I*a*r)*p,A[6]=(c*o*Q-i*h*Q-c*C*t+I*h*t+i*C*r-I*o*r)*p,A[7]=(i*a*Q-e*o*Q+e*C*t-I*a*t-i*C*n+I*o*n)*p,A[8]=S*p,A[9]=(c*s*Q-e*w*Q-c*g*n+I*w*n+e*g*r-I*s*r)*p,A[10]=(i*w*Q-c*E*Q+c*g*t-I*w*t-i*g*r+I*E*r)*p,A[11]=(e*E*Q-i*s*Q-e*g*t+I*s*t+i*g*n-I*E*n)*p,A[12]=U*p,A[13]=(e*w*C-c*s*C+c*g*a-I*w*a-e*g*h+I*s*h)*p,A[14]=(c*E*C-i*w*C-c*g*o+I*w*o+i*g*h-I*E*h)*p,A[15]=(i*s*C-e*E*C+e*g*o-I*s*o-i*g*a+I*E*a)*p,this}scale(A){let I=this.elements,g=A.x,C=A.y,Q=A.z;return I[0]*=g,I[4]*=C,I[8]*=Q,I[1]*=g,I[5]*=C,I[9]*=Q,I[2]*=g,I[6]*=C,I[10]*=Q,I[3]*=g,I[7]*=C,I[11]*=Q,this}getMaxScaleOnAxis(){let A=this.elements,I=A[0]*A[0]+A[1]*A[1]+A[2]*A[2],g=A[4]*A[4]+A[5]*A[5]+A[6]*A[6],C=A[8]*A[8]+A[9]*A[9]+A[10]*A[10];return Math.sqrt(Math.max(I,g,C))}makeTranslation(A,I,g){return A.isVector3?this.set(1,0,0,A.x,0,1,0,A.y,0,0,1,A.z,0,0,0,1):this.set(1,0,0,A,0,1,0,I,0,0,1,g,0,0,0,1),this}makeRotationX(A){let I=Math.cos(A),g=Math.sin(A);return this.set(1,0,0,0,0,I,-g,0,0,g,I,0,0,0,0,1),this}makeRotationY(A){let I=Math.cos(A),g=Math.sin(A);return this.set(I,0,g,0,0,1,0,0,-g,0,I,0,0,0,0,1),this}makeRotationZ(A){let I=Math.cos(A),g=Math.sin(A);return this.set(I,-g,0,0,g,I,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(A,I){let g=Math.cos(I),C=Math.sin(I),Q=1-g,i=A.x,E=A.y,o=A.z,t=Q*i,e=Q*E;return this.set(t*i+g,t*E-C*o,t*o+C*E,0,t*E+C*o,e*E+g,e*o-C*i,0,t*o-C*E,e*o+C*i,Q*o*o+g,0,0,0,0,1),this}makeScale(A,I,g){return this.set(A,0,0,0,0,I,0,0,0,0,g,0,0,0,0,1),this}makeShear(A,I,g,C,Q,i){return this.set(1,g,Q,0,A,1,i,0,I,C,1,0,0,0,0,1),this}compose(A,I,g){let C=this.elements,Q=I._x,i=I._y,E=I._z,o=I._w,t=Q+Q,e=i+i,s=E+E,a=Q*t,n=Q*e,c=Q*s,w=i*e,h=i*s,r=E*s,k=o*t,l=o*e,S=o*s,U=g.x,N=g.y,p=g.z;return C[0]=(1-(w+r))*U,C[1]=(n+S)*U,C[2]=(c-l)*U,C[3]=0,C[4]=(n-S)*N,C[5]=(1-(a+r))*N,C[6]=(h+k)*N,C[7]=0,C[8]=(c+l)*p,C[9]=(h-k)*p,C[10]=(1-(a+w))*p,C[11]=0,C[12]=A.x,C[13]=A.y,C[14]=A.z,C[15]=1,this}decompose(A,I,g){let C=this.elements,Q=XB.set(C[0],C[1],C[2]).length(),i=XB.set(C[4],C[5],C[6]).length(),E=XB.set(C[8],C[9],C[10]).length();this.determinant()<0&&(Q=-Q),A.x=C[12],A.y=C[13],A.z=C[14],Zg.copy(this);let t=1/Q,e=1/i,s=1/E;return Zg.elements[0]*=t,Zg.elements[1]*=t,Zg.elements[2]*=t,Zg.elements[4]*=e,Zg.elements[5]*=e,Zg.elements[6]*=e,Zg.elements[8]*=s,Zg.elements[9]*=s,Zg.elements[10]*=s,I.setFromRotationMatrix(Zg),g.x=Q,g.y=i,g.z=E,this}makePerspective(A,I,g,C,Q,i,E=Wg,o=!1){let t=this.elements,e=2*Q/(I-A),s=2*Q/(g-C),a=(I+A)/(I-A),n=(g+C)/(g-C),c,w;if(o)c=Q/(i-Q),w=i*Q/(i-Q);else if(E===Wg)c=-(i+Q)/(i-Q),w=-2*i*Q/(i-Q);else if(E===mi)c=-i/(i-Q),w=-i*Q/(i-Q);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+E);return t[0]=e,t[4]=0,t[8]=a,t[12]=0,t[1]=0,t[5]=s,t[9]=n,t[13]=0,t[2]=0,t[6]=0,t[10]=c,t[14]=w,t[3]=0,t[7]=0,t[11]=-1,t[15]=0,this}makeOrthographic(A,I,g,C,Q,i,E=Wg,o=!1){let t=this.elements,e=2/(I-A),s=2/(g-C),a=-(I+A)/(I-A),n=-(g+C)/(g-C),c,w;if(o)c=1/(i-Q),w=i/(i-Q);else if(E===Wg)c=-2/(i-Q),w=-(i+Q)/(i-Q);else if(E===mi)c=-1/(i-Q),w=-Q/(i-Q);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+E);return t[0]=e,t[4]=0,t[8]=0,t[12]=a,t[1]=0,t[5]=s,t[9]=0,t[13]=n,t[2]=0,t[6]=0,t[10]=c,t[14]=w,t[3]=0,t[7]=0,t[11]=0,t[15]=1,this}equals(A){let I=this.elements,g=A.elements;for(let C=0;C<16;C++)if(I[C]!==g[C])return!1;return!0}fromArray(A,I=0){for(let g=0;g<16;g++)this.elements[g]=A[g+I];return this}toArray(A=[],I=0){let g=this.elements;return A[I]=g[0],A[I+1]=g[1],A[I+2]=g[2],A[I+3]=g[3],A[I+4]=g[4],A[I+5]=g[5],A[I+6]=g[6],A[I+7]=g[7],A[I+8]=g[8],A[I+9]=g[9],A[I+10]=g[10],A[I+11]=g[11],A[I+12]=g[12],A[I+13]=g[13],A[I+14]=g[14],A[I+15]=g[15],A}},XB=new f,Zg=new YA,Gc=new f(0,0,0),kc=new f(1,1,1),OC=new f,No=new f,Gg=new f,oD=new YA,tD=new MI,rg=class B{constructor(A=0,I=0,g=0,C=B.DEFAULT_ORDER){this.isEuler=!0,this._x=A,this._y=I,this._z=g,this._order=C}get x(){return this._x}set x(A){this._x=A,this._onChangeCallback()}get y(){return this._y}set y(A){this._y=A,this._onChangeCallback()}get z(){return this._z}set z(A){this._z=A,this._onChangeCallback()}get order(){return this._order}set order(A){this._order=A,this._onChangeCallback()}set(A,I,g,C=this._order){return this._x=A,this._y=I,this._z=g,this._order=C,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(A){return this._x=A._x,this._y=A._y,this._z=A._z,this._order=A._order,this._onChangeCallback(),this}setFromRotationMatrix(A,I=this._order,g=!0){let C=A.elements,Q=C[0],i=C[4],E=C[8],o=C[1],t=C[5],e=C[9],s=C[2],a=C[6],n=C[10];switch(I){case"XYZ":this._y=Math.asin(II(E,-1,1)),Math.abs(E)<.9999999?(this._x=Math.atan2(-e,n),this._z=Math.atan2(-i,Q)):(this._x=Math.atan2(a,t),this._z=0);break;case"YXZ":this._x=Math.asin(-II(e,-1,1)),Math.abs(e)<.9999999?(this._y=Math.atan2(E,n),this._z=Math.atan2(o,t)):(this._y=Math.atan2(-s,Q),this._z=0);break;case"ZXY":this._x=Math.asin(II(a,-1,1)),Math.abs(a)<.9999999?(this._y=Math.atan2(-s,n),this._z=Math.atan2(-i,t)):(this._y=0,this._z=Math.atan2(o,Q));break;case"ZYX":this._y=Math.asin(-II(s,-1,1)),Math.abs(s)<.9999999?(this._x=Math.atan2(a,n),this._z=Math.atan2(o,Q)):(this._x=0,this._z=Math.atan2(-i,t));break;case"YZX":this._z=Math.asin(II(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-e,t),this._y=Math.atan2(-s,Q)):(this._x=0,this._y=Math.atan2(E,n));break;case"XZY":this._z=Math.asin(-II(i,-1,1)),Math.abs(i)<.9999999?(this._x=Math.atan2(a,t),this._y=Math.atan2(E,Q)):(this._x=Math.atan2(-e,n),this._y=0);break;default:console.warn("THREE.Euler: .setFromRotationMatrix() encountered an unknown order: "+I)}return this._order=I,g===!0&&this._onChangeCallback(),this}setFromQuaternion(A,I,g){return oD.makeRotationFromQuaternion(A),this.setFromRotationMatrix(oD,I,g)}setFromVector3(A,I=this._order){return this.set(A.x,A.y,A.z,I)}reorder(A){return tD.setFromEuler(this),this.setFromQuaternion(tD,A)}equals(A){return A._x===this._x&&A._y===this._y&&A._z===this._z&&A._order===this._order}fromArray(A){return this._x=A[0],this._y=A[1],this._z=A[2],A[3]!==void 0&&(this._order=A[3]),this._onChangeCallback(),this}toArray(A=[],I=0){return A[I]=this._x,A[I+1]=this._y,A[I+2]=this._z,A[I+3]=this._order,A}_onChange(A){return this._onChangeCallback=A,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};rg.DEFAULT_ORDER="XYZ";var Ti=class{constructor(){this.mask=1}set(A){this.mask=(1<<A|0)>>>0}enable(A){this.mask|=1<<A|0}enableAll(){this.mask=-1}toggle(A){this.mask^=1<<A|0}disable(A){this.mask&=~(1<<A|0)}disableAll(){this.mask=0}test(A){return(this.mask&A.mask)!==0}isEnabled(A){return(this.mask&(1<<A|0))!==0}},Mc=0,eD=new f,zB=new MI,kC=new YA,Fo=new f,Fi=new f,Kc=new f,Uc=new MI,sD=new f(1,0,0),aD=new f(0,1,0),nD=new f(0,0,1),DD={type:"added"},Nc={type:"removed"},$B={type:"childadded",child:null},Ds={type:"childremoved",child:null},FI=class B extends BC{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Mc++}),this.uuid=jg(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=B.DEFAULT_UP.clone();let A=new f,I=new rg,g=new MI,C=new f(1,1,1);function Q(){g.setFromEuler(I,!1)}function i(){I.setFromQuaternion(g,void 0,!1)}I._onChange(Q),g._onChange(i),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:A},rotation:{configurable:!0,enumerable:!0,value:I},quaternion:{configurable:!0,enumerable:!0,value:g},scale:{configurable:!0,enumerable:!0,value:C},modelViewMatrix:{value:new YA},normalMatrix:{value:new _A}}),this.matrix=new YA,this.matrixWorld=new YA,this.matrixAutoUpdate=B.DEFAULT_MATRIX_AUTO_UPDATE,this.matrixWorldAutoUpdate=B.DEFAULT_MATRIX_WORLD_AUTO_UPDATE,this.matrixWorldNeedsUpdate=!1,this.layers=new Ti,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.userData={}}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(A){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(A),this.matrix.decompose(this.position,this.quaternion,this.scale)}applyQuaternion(A){return this.quaternion.premultiply(A),this}setRotationFromAxisAngle(A,I){this.quaternion.setFromAxisAngle(A,I)}setRotationFromEuler(A){this.quaternion.setFromEuler(A,!0)}setRotationFromMatrix(A){this.quaternion.setFromRotationMatrix(A)}setRotationFromQuaternion(A){this.quaternion.copy(A)}rotateOnAxis(A,I){return zB.setFromAxisAngle(A,I),this.quaternion.multiply(zB),this}rotateOnWorldAxis(A,I){return zB.setFromAxisAngle(A,I),this.quaternion.premultiply(zB),this}rotateX(A){return this.rotateOnAxis(sD,A)}rotateY(A){return this.rotateOnAxis(aD,A)}rotateZ(A){return this.rotateOnAxis(nD,A)}translateOnAxis(A,I){return eD.copy(A).applyQuaternion(this.quaternion),this.position.add(eD.multiplyScalar(I)),this}translateX(A){return this.translateOnAxis(sD,A)}translateY(A){return this.translateOnAxis(aD,A)}translateZ(A){return this.translateOnAxis(nD,A)}localToWorld(A){return this.updateWorldMatrix(!0,!1),A.applyMatrix4(this.matrixWorld)}worldToLocal(A){return this.updateWorldMatrix(!0,!1),A.applyMatrix4(kC.copy(this.matrixWorld).invert())}lookAt(A,I,g){A.isVector3?Fo.copy(A):Fo.set(A,I,g);let C=this.parent;this.updateWorldMatrix(!0,!1),Fi.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?kC.lookAt(Fi,Fo,this.up):kC.lookAt(Fo,Fi,this.up),this.quaternion.setFromRotationMatrix(kC),C&&(kC.extractRotation(C.matrixWorld),zB.setFromRotationMatrix(kC),this.quaternion.premultiply(zB.invert()))}add(A){if(arguments.length>1){for(let I=0;I<arguments.length;I++)this.add(arguments[I]);return this}return A===this?(console.error("THREE.Object3D.add: object can't be added as a child of itself.",A),this):(A&&A.isObject3D?(A.removeFromParent(),A.parent=this,this.children.push(A),A.dispatchEvent(DD),$B.child=A,this.dispatchEvent($B),$B.child=null):console.error("THREE.Object3D.add: object not an instance of THREE.Object3D.",A),this)}remove(A){if(arguments.length>1){for(let g=0;g<arguments.length;g++)this.remove(arguments[g]);return this}let I=this.children.indexOf(A);return I!==-1&&(A.parent=null,this.children.splice(I,1),A.dispatchEvent(Nc),Ds.child=A,this.dispatchEvent(Ds),Ds.child=null),this}removeFromParent(){let A=this.parent;return A!==null&&A.remove(this),this}clear(){return this.remove(...this.children)}attach(A){return this.updateWorldMatrix(!0,!1),kC.copy(this.matrixWorld).invert(),A.parent!==null&&(A.parent.updateWorldMatrix(!0,!1),kC.multiply(A.parent.matrixWorld)),A.applyMatrix4(kC),A.removeFromParent(),A.parent=this,this.children.push(A),A.updateWorldMatrix(!1,!0),A.dispatchEvent(DD),$B.child=A,this.dispatchEvent($B),$B.child=null,this}getObjectById(A){return this.getObjectByProperty("id",A)}getObjectByName(A){return this.getObjectByProperty("name",A)}getObjectByProperty(A,I){if(this[A]===I)return this;for(let g=0,C=this.children.length;g<C;g++){let i=this.children[g].getObjectByProperty(A,I);if(i!==void 0)return i}}getObjectsByProperty(A,I,g=[]){this[A]===I&&g.push(this);let C=this.children;for(let Q=0,i=C.length;Q<i;Q++)C[Q].getObjectsByProperty(A,I,g);return g}getWorldPosition(A){return this.updateWorldMatrix(!0,!1),A.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(A){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Fi,A,Kc),A}getWorldScale(A){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Fi,Uc,A),A}getWorldDirection(A){this.updateWorldMatrix(!0,!1);let I=this.matrixWorld.elements;return A.set(I[8],I[9],I[10]).normalize()}raycast(){}traverse(A){A(this);let I=this.children;for(let g=0,C=I.length;g<C;g++)I[g].traverse(A)}traverseVisible(A){if(this.visible===!1)return;A(this);let I=this.children;for(let g=0,C=I.length;g<C;g++)I[g].traverseVisible(A)}traverseAncestors(A){let I=this.parent;I!==null&&(A(I),I.traverseAncestors(A))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale),this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(A){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||A)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,A=!0);let I=this.children;for(let g=0,C=I.length;g<C;g++)I[g].updateMatrixWorld(A)}updateWorldMatrix(A,I){let g=this.parent;if(A===!0&&g!==null&&g.updateWorldMatrix(!0,!1),this.matrixAutoUpdate&&this.updateMatrix(),this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),I===!0){let C=this.children;for(let Q=0,i=C.length;Q<i;Q++)C[Q].updateWorldMatrix(!1,!0)}}toJSON(A){let I=A===void 0||typeof A=="string",g={};I&&(A={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},g.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let C={};C.uuid=this.uuid,C.type=this.type,this.name!==""&&(C.name=this.name),this.castShadow===!0&&(C.castShadow=!0),this.receiveShadow===!0&&(C.receiveShadow=!0),this.visible===!1&&(C.visible=!1),this.frustumCulled===!1&&(C.frustumCulled=!1),this.renderOrder!==0&&(C.renderOrder=this.renderOrder),Object.keys(this.userData).length>0&&(C.userData=this.userData),C.layers=this.layers.mask,C.matrix=this.matrix.toArray(),C.up=this.up.toArray(),this.matrixAutoUpdate===!1&&(C.matrixAutoUpdate=!1),this.isInstancedMesh&&(C.type="InstancedMesh",C.count=this.count,C.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(C.instanceColor=this.instanceColor.toJSON())),this.isBatchedMesh&&(C.type="BatchedMesh",C.perObjectFrustumCulled=this.perObjectFrustumCulled,C.sortObjects=this.sortObjects,C.drawRanges=this._drawRanges,C.reservedRanges=this._reservedRanges,C.geometryInfo=this._geometryInfo.map(E=>({...E,boundingBox:E.boundingBox?E.boundingBox.toJSON():void 0,boundingSphere:E.boundingSphere?E.boundingSphere.toJSON():void 0})),C.instanceInfo=this._instanceInfo.map(E=>({...E})),C.availableInstanceIds=this._availableInstanceIds.slice(),C.availableGeometryIds=this._availableGeometryIds.slice(),C.nextIndexStart=this._nextIndexStart,C.nextVertexStart=this._nextVertexStart,C.geometryCount=this._geometryCount,C.maxInstanceCount=this._maxInstanceCount,C.maxVertexCount=this._maxVertexCount,C.maxIndexCount=this._maxIndexCount,C.geometryInitialized=this._geometryInitialized,C.matricesTexture=this._matricesTexture.toJSON(A),C.indirectTexture=this._indirectTexture.toJSON(A),this._colorsTexture!==null&&(C.colorsTexture=this._colorsTexture.toJSON(A)),this.boundingSphere!==null&&(C.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(C.boundingBox=this.boundingBox.toJSON()));function Q(E,o){return E[o.uuid]===void 0&&(E[o.uuid]=o.toJSON(A)),o.uuid}if(this.isScene)this.background&&(this.background.isColor?C.background=this.background.toJSON():this.background.isTexture&&(C.background=this.background.toJSON(A).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(C.environment=this.environment.toJSON(A).uuid);else if(this.isMesh||this.isLine||this.isPoints){C.geometry=Q(A.geometries,this.geometry);let E=this.geometry.parameters;if(E!==void 0&&E.shapes!==void 0){let o=E.shapes;if(Array.isArray(o))for(let t=0,e=o.length;t<e;t++){let s=o[t];Q(A.shapes,s)}else Q(A.shapes,o)}}if(this.isSkinnedMesh&&(C.bindMode=this.bindMode,C.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(Q(A.skeletons,this.skeleton),C.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let E=[];for(let o=0,t=this.material.length;o<t;o++)E.push(Q(A.materials,this.material[o]));C.material=E}else C.material=Q(A.materials,this.material);if(this.children.length>0){C.children=[];for(let E=0;E<this.children.length;E++)C.children.push(this.children[E].toJSON(A).object)}if(this.animations.length>0){C.animations=[];for(let E=0;E<this.animations.length;E++){let o=this.animations[E];C.animations.push(Q(A.animations,o))}}if(I){let E=i(A.geometries),o=i(A.materials),t=i(A.textures),e=i(A.images),s=i(A.shapes),a=i(A.skeletons),n=i(A.animations),c=i(A.nodes);E.length>0&&(g.geometries=E),o.length>0&&(g.materials=o),t.length>0&&(g.textures=t),e.length>0&&(g.images=e),s.length>0&&(g.shapes=s),a.length>0&&(g.skeletons=a),n.length>0&&(g.animations=n),c.length>0&&(g.nodes=c)}return g.object=C,g;function i(E){let o=[];for(let t in E){let e=E[t];delete e.metadata,o.push(e)}return o}}clone(A){return new this.constructor().copy(this,A)}copy(A,I=!0){if(this.name=A.name,this.up.copy(A.up),this.position.copy(A.position),this.rotation.order=A.rotation.order,this.quaternion.copy(A.quaternion),this.scale.copy(A.scale),this.matrix.copy(A.matrix),this.matrixWorld.copy(A.matrixWorld),this.matrixAutoUpdate=A.matrixAutoUpdate,this.matrixWorldAutoUpdate=A.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=A.matrixWorldNeedsUpdate,this.layers.mask=A.layers.mask,this.visible=A.visible,this.castShadow=A.castShadow,this.receiveShadow=A.receiveShadow,this.frustumCulled=A.frustumCulled,this.renderOrder=A.renderOrder,this.animations=A.animations.slice(),this.userData=JSON.parse(JSON.stringify(A.userData)),I===!0)for(let g=0;g<A.children.length;g++){let C=A.children[g];this.add(C.clone())}return this}};FI.DEFAULT_UP=new f(0,1,0);FI.DEFAULT_MATRIX_AUTO_UPDATE=!0;FI.DEFAULT_MATRIX_WORLD_AUTO_UPDATE=!0;var vg=new f,MC=new f,rs=new f,KC=new f,AQ=new f,IQ=new f,rD=new f,hs=new f,cs=new f,ws=new f,Ss=new tI,ls=new tI,ys=new tI,vC=class B{constructor(A=new f,I=new f,g=new f){this.a=A,this.b=I,this.c=g}static getNormal(A,I,g,C){C.subVectors(g,I),vg.subVectors(A,I),C.cross(vg);let Q=C.lengthSq();return Q>0?C.multiplyScalar(1/Math.sqrt(Q)):C.set(0,0,0)}static getBarycoord(A,I,g,C,Q){vg.subVectors(C,I),MC.subVectors(g,I),rs.subVectors(A,I);let i=vg.dot(vg),E=vg.dot(MC),o=vg.dot(rs),t=MC.dot(MC),e=MC.dot(rs),s=i*t-E*E;if(s===0)return Q.set(0,0,0),null;let a=1/s,n=(t*o-E*e)*a,c=(i*e-E*o)*a;return Q.set(1-n-c,c,n)}static containsPoint(A,I,g,C){return this.getBarycoord(A,I,g,C,KC)===null?!1:KC.x>=0&&KC.y>=0&&KC.x+KC.y<=1}static getInterpolation(A,I,g,C,Q,i,E,o){return this.getBarycoord(A,I,g,C,KC)===null?(o.x=0,o.y=0,"z"in o&&(o.z=0),"w"in o&&(o.w=0),null):(o.setScalar(0),o.addScaledVector(Q,KC.x),o.addScaledVector(i,KC.y),o.addScaledVector(E,KC.z),o)}static getInterpolatedAttribute(A,I,g,C,Q,i){return Ss.setScalar(0),ls.setScalar(0),ys.setScalar(0),Ss.fromBufferAttribute(A,I),ls.fromBufferAttribute(A,g),ys.fromBufferAttribute(A,C),i.setScalar(0),i.addScaledVector(Ss,Q.x),i.addScaledVector(ls,Q.y),i.addScaledVector(ys,Q.z),i}static isFrontFacing(A,I,g,C){return vg.subVectors(g,I),MC.subVectors(A,I),vg.cross(MC).dot(C)<0}set(A,I,g){return this.a.copy(A),this.b.copy(I),this.c.copy(g),this}setFromPointsAndIndices(A,I,g,C){return this.a.copy(A[I]),this.b.copy(A[g]),this.c.copy(A[C]),this}setFromAttributeAndIndices(A,I,g,C){return this.a.fromBufferAttribute(A,I),this.b.fromBufferAttribute(A,g),this.c.fromBufferAttribute(A,C),this}clone(){return new this.constructor().copy(this)}copy(A){return this.a.copy(A.a),this.b.copy(A.b),this.c.copy(A.c),this}getArea(){return vg.subVectors(this.c,this.b),MC.subVectors(this.a,this.b),vg.cross(MC).length()*.5}getMidpoint(A){return A.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(A){return B.getNormal(this.a,this.b,this.c,A)}getPlane(A){return A.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(A,I){return B.getBarycoord(A,this.a,this.b,this.c,I)}getInterpolation(A,I,g,C,Q){return B.getInterpolation(A,this.a,this.b,this.c,I,g,C,Q)}containsPoint(A){return B.containsPoint(A,this.a,this.b,this.c)}isFrontFacing(A){return B.isFrontFacing(this.a,this.b,this.c,A)}intersectsBox(A){return A.intersectsTriangle(this)}closestPointToPoint(A,I){let g=this.a,C=this.b,Q=this.c,i,E;AQ.subVectors(C,g),IQ.subVectors(Q,g),hs.subVectors(A,g);let o=AQ.dot(hs),t=IQ.dot(hs);if(o<=0&&t<=0)return I.copy(g);cs.subVectors(A,C);let e=AQ.dot(cs),s=IQ.dot(cs);if(e>=0&&s<=e)return I.copy(C);let a=o*s-e*t;if(a<=0&&o>=0&&e<=0)return i=o/(o-e),I.copy(g).addScaledVector(AQ,i);ws.subVectors(A,Q);let n=AQ.dot(ws),c=IQ.dot(ws);if(c>=0&&n<=c)return I.copy(Q);let w=n*t-o*c;if(w<=0&&t>=0&&c<=0)return E=t/(t-c),I.copy(g).addScaledVector(IQ,E);let h=e*c-n*s;if(h<=0&&s-e>=0&&n-c>=0)return rD.subVectors(Q,C),E=(s-e)/(s-e+(n-c)),I.copy(C).addScaledVector(rD,E);let r=1/(h+w+a);return i=w*r,E=a*r,I.copy(g).addScaledVector(AQ,i).addScaledVector(IQ,E)}equals(A){return A.a.equals(this.a)&&A.b.equals(this.b)&&A.c.equals(this.c)}},dr={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},_C={h:0,s:0,l:0},Jo={h:0,s:0,l:0};function Gs(B,A,I){return I<0&&(I+=1),I>1&&(I-=1),I<1/6?B+(A-B)*6*I:I<1/2?A:I<2/3?B+(A-B)*6*(2/3-I):B}var fA=class{constructor(A,I,g){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(A,I,g)}set(A,I,g){if(I===void 0&&g===void 0){let C=A;C&&C.isColor?this.copy(C):typeof C=="number"?this.setHex(C):typeof C=="string"&&this.setStyle(C)}else this.setRGB(A,I,g);return this}setScalar(A){return this.r=A,this.g=A,this.b=A,this}setHex(A,I=dI){return A=Math.floor(A),this.r=(A>>16&255)/255,this.g=(A>>8&255)/255,this.b=(A&255)/255,QI.colorSpaceToWorking(this,I),this}setRGB(A,I,g,C=QI.workingColorSpace){return this.r=A,this.g=I,this.b=g,QI.colorSpaceToWorking(this,C),this}setHSL(A,I,g,C=QI.workingColorSpace){if(A=Ca(A,1),I=II(I,0,1),g=II(g,0,1),I===0)this.r=this.g=this.b=g;else{let Q=g<=.5?g*(1+I):g+I-g*I,i=2*g-Q;this.r=Gs(i,Q,A+1/3),this.g=Gs(i,Q,A),this.b=Gs(i,Q,A-1/3)}return QI.colorSpaceToWorking(this,C),this}setStyle(A,I=dI){function g(Q){Q!==void 0&&parseFloat(Q)<1&&console.warn("THREE.Color: Alpha component of "+A+" will be ignored.")}let C;if(C=/^(\w+)\(([^\)]*)\)/.exec(A)){let Q,i=C[1],E=C[2];switch(i){case"rgb":case"rgba":if(Q=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(E))return g(Q[4]),this.setRGB(Math.min(255,parseInt(Q[1],10))/255,Math.min(255,parseInt(Q[2],10))/255,Math.min(255,parseInt(Q[3],10))/255,I);if(Q=/^\s*(\d+)\%\s*,\s*(\d+)\%\s*,\s*(\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(E))return g(Q[4]),this.setRGB(Math.min(100,parseInt(Q[1],10))/100,Math.min(100,parseInt(Q[2],10))/100,Math.min(100,parseInt(Q[3],10))/100,I);break;case"hsl":case"hsla":if(Q=/^\s*(\d*\.?\d+)\s*,\s*(\d*\.?\d+)\%\s*,\s*(\d*\.?\d+)\%\s*(?:,\s*(\d*\.?\d+)\s*)?$/.exec(E))return g(Q[4]),this.setHSL(parseFloat(Q[1])/360,parseFloat(Q[2])/100,parseFloat(Q[3])/100,I);break;default:console.warn("THREE.Color: Unknown color model "+A)}}else if(C=/^\#([A-Fa-f\d]+)$/.exec(A)){let Q=C[1],i=Q.length;if(i===3)return this.setRGB(parseInt(Q.charAt(0),16)/15,parseInt(Q.charAt(1),16)/15,parseInt(Q.charAt(2),16)/15,I);if(i===6)return this.setHex(parseInt(Q,16),I);console.warn("THREE.Color: Invalid hex color "+A)}else if(A&&A.length>0)return this.setColorName(A,I);return this}setColorName(A,I=dI){let g=dr[A.toLowerCase()];return g!==void 0?this.setHex(g,I):console.warn("THREE.Color: Unknown color "+A),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(A){return this.r=A.r,this.g=A.g,this.b=A.b,this}copySRGBToLinear(A){return this.r=NC(A.r),this.g=NC(A.g),this.b=NC(A.b),this}copyLinearToSRGB(A){return this.r=EQ(A.r),this.g=EQ(A.g),this.b=EQ(A.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(A=dI){return QI.workingToColorSpace(Qg.copy(this),A),Math.round(II(Qg.r*255,0,255))*65536+Math.round(II(Qg.g*255,0,255))*256+Math.round(II(Qg.b*255,0,255))}getHexString(A=dI){return("000000"+this.getHex(A).toString(16)).slice(-6)}getHSL(A,I=QI.workingColorSpace){QI.workingToColorSpace(Qg.copy(this),I);let g=Qg.r,C=Qg.g,Q=Qg.b,i=Math.max(g,C,Q),E=Math.min(g,C,Q),o,t,e=(E+i)/2;if(E===i)o=0,t=0;else{let s=i-E;switch(t=e<=.5?s/(i+E):s/(2-i-E),i){case g:o=(C-Q)/s+(C<Q?6:0);break;case C:o=(Q-g)/s+2;break;case Q:o=(g-C)/s+4;break}o/=6}return A.h=o,A.s=t,A.l=e,A}getRGB(A,I=QI.workingColorSpace){return QI.workingToColorSpace(Qg.copy(this),I),A.r=Qg.r,A.g=Qg.g,A.b=Qg.b,A}getStyle(A=dI){QI.workingToColorSpace(Qg.copy(this),A);let I=Qg.r,g=Qg.g,C=Qg.b;return A!==dI?`color(${A} ${I.toFixed(3)} ${g.toFixed(3)} ${C.toFixed(3)})`:`rgb(${Math.round(I*255)},${Math.round(g*255)},${Math.round(C*255)})`}offsetHSL(A,I,g){return this.getHSL(_C),this.setHSL(_C.h+A,_C.s+I,_C.l+g)}add(A){return this.r+=A.r,this.g+=A.g,this.b+=A.b,this}addColors(A,I){return this.r=A.r+I.r,this.g=A.g+I.g,this.b=A.b+I.b,this}addScalar(A){return this.r+=A,this.g+=A,this.b+=A,this}sub(A){return this.r=Math.max(0,this.r-A.r),this.g=Math.max(0,this.g-A.g),this.b=Math.max(0,this.b-A.b),this}multiply(A){return this.r*=A.r,this.g*=A.g,this.b*=A.b,this}multiplyScalar(A){return this.r*=A,this.g*=A,this.b*=A,this}lerp(A,I){return this.r+=(A.r-this.r)*I,this.g+=(A.g-this.g)*I,this.b+=(A.b-this.b)*I,this}lerpColors(A,I,g){return this.r=A.r+(I.r-A.r)*g,this.g=A.g+(I.g-A.g)*g,this.b=A.b+(I.b-A.b)*g,this}lerpHSL(A,I){this.getHSL(_C),A.getHSL(Jo);let g=Yi(_C.h,Jo.h,I),C=Yi(_C.s,Jo.s,I),Q=Yi(_C.l,Jo.l,I);return this.setHSL(g,C,Q),this}setFromVector3(A){return this.r=A.x,this.g=A.y,this.b=A.z,this}applyMatrix3(A){let I=this.r,g=this.g,C=this.b,Q=A.elements;return this.r=Q[0]*I+Q[3]*g+Q[6]*C,this.g=Q[1]*I+Q[4]*g+Q[7]*C,this.b=Q[2]*I+Q[5]*g+Q[8]*C,this}equals(A){return A.r===this.r&&A.g===this.g&&A.b===this.b}fromArray(A,I=0){return this.r=A[I],this.g=A[I+1],this.b=A[I+2],this}toArray(A=[],I=0){return A[I]=this.r,A[I+1]=this.g,A[I+2]=this.b,A}fromBufferAttribute(A,I){return this.r=A.getX(I),this.g=A.getY(I),this.b=A.getZ(I),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},Qg=new fA;fA.NAMES=dr;var Fc=0,hg=class extends BC{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:Fc++}),this.uuid=jg(),this.name="",this.type="Material",this.blending=hB,this.side=Vg,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=Wo,this.blendDst=jo,this.blendEquation=PC,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new fA(0,0,0),this.blendAlpha=0,this.depthFunc=cB,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=us,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=nB,this.stencilZFail=nB,this.stencilZPass=nB,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(A){this._alphaTest>0!=A>0&&this.version++,this._alphaTest=A}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(A){if(A!==void 0)for(let I in A){let g=A[I];if(g===void 0){console.warn(`THREE.Material: parameter '${I}' has value of undefined.`);continue}let C=this[I];if(C===void 0){console.warn(`THREE.Material: '${I}' is not a property of THREE.${this.type}.`);continue}C&&C.isColor?C.set(g):C&&C.isVector3&&g&&g.isVector3?C.copy(g):this[I]=g}}toJSON(A){let I=A===void 0||typeof A=="string";I&&(A={textures:{},images:{}});let g={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};g.uuid=this.uuid,g.type=this.type,this.name!==""&&(g.name=this.name),this.color&&this.color.isColor&&(g.color=this.color.getHex()),this.roughness!==void 0&&(g.roughness=this.roughness),this.metalness!==void 0&&(g.metalness=this.metalness),this.sheen!==void 0&&(g.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(g.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(g.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(g.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&this.emissiveIntensity!==1&&(g.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(g.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(g.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(g.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(g.shininess=this.shininess),this.clearcoat!==void 0&&(g.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(g.clearcoatRoughness=this.clearcoatRoughness),this.clearcoatMap&&this.clearcoatMap.isTexture&&(g.clearcoatMap=this.clearcoatMap.toJSON(A).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(g.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(A).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(g.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(A).uuid,g.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(g.sheenColorMap=this.sheenColorMap.toJSON(A).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(g.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(A).uuid),this.dispersion!==void 0&&(g.dispersion=this.dispersion),this.iridescence!==void 0&&(g.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(g.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessRange!==void 0&&(g.iridescenceThicknessRange=this.iridescenceThicknessRange),this.iridescenceMap&&this.iridescenceMap.isTexture&&(g.iridescenceMap=this.iridescenceMap.toJSON(A).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(g.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(A).uuid),this.anisotropy!==void 0&&(g.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(g.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(g.anisotropyMap=this.anisotropyMap.toJSON(A).uuid),this.map&&this.map.isTexture&&(g.map=this.map.toJSON(A).uuid),this.matcap&&this.matcap.isTexture&&(g.matcap=this.matcap.toJSON(A).uuid),this.alphaMap&&this.alphaMap.isTexture&&(g.alphaMap=this.alphaMap.toJSON(A).uuid),this.lightMap&&this.lightMap.isTexture&&(g.lightMap=this.lightMap.toJSON(A).uuid,g.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(g.aoMap=this.aoMap.toJSON(A).uuid,g.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(g.bumpMap=this.bumpMap.toJSON(A).uuid,g.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(g.normalMap=this.normalMap.toJSON(A).uuid,g.normalMapType=this.normalMapType,g.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(g.displacementMap=this.displacementMap.toJSON(A).uuid,g.displacementScale=this.displacementScale,g.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(g.roughnessMap=this.roughnessMap.toJSON(A).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(g.metalnessMap=this.metalnessMap.toJSON(A).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(g.emissiveMap=this.emissiveMap.toJSON(A).uuid),this.specularMap&&this.specularMap.isTexture&&(g.specularMap=this.specularMap.toJSON(A).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(g.specularIntensityMap=this.specularIntensityMap.toJSON(A).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(g.specularColorMap=this.specularColorMap.toJSON(A).uuid),this.envMap&&this.envMap.isTexture&&(g.envMap=this.envMap.toJSON(A).uuid,this.combine!==void 0&&(g.combine=this.combine)),this.envMapRotation!==void 0&&(g.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(g.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(g.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(g.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(g.gradientMap=this.gradientMap.toJSON(A).uuid),this.transmission!==void 0&&(g.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(g.transmissionMap=this.transmissionMap.toJSON(A).uuid),this.thickness!==void 0&&(g.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(g.thicknessMap=this.thicknessMap.toJSON(A).uuid),this.attenuationDistance!==void 0&&this.attenuationDistance!==1/0&&(g.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(g.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(g.size=this.size),this.shadowSide!==null&&(g.shadowSide=this.shadowSide),this.sizeAttenuation!==void 0&&(g.sizeAttenuation=this.sizeAttenuation),this.blending!==hB&&(g.blending=this.blending),this.side!==Vg&&(g.side=this.side),this.vertexColors===!0&&(g.vertexColors=!0),this.opacity<1&&(g.opacity=this.opacity),this.transparent===!0&&(g.transparent=!0),this.blendSrc!==Wo&&(g.blendSrc=this.blendSrc),this.blendDst!==jo&&(g.blendDst=this.blendDst),this.blendEquation!==PC&&(g.blendEquation=this.blendEquation),this.blendSrcAlpha!==null&&(g.blendSrcAlpha=this.blendSrcAlpha),this.blendDstAlpha!==null&&(g.blendDstAlpha=this.blendDstAlpha),this.blendEquationAlpha!==null&&(g.blendEquationAlpha=this.blendEquationAlpha),this.blendColor&&this.blendColor.isColor&&(g.blendColor=this.blendColor.getHex()),this.blendAlpha!==0&&(g.blendAlpha=this.blendAlpha),this.depthFunc!==cB&&(g.depthFunc=this.depthFunc),this.depthTest===!1&&(g.depthTest=this.depthTest),this.depthWrite===!1&&(g.depthWrite=this.depthWrite),this.colorWrite===!1&&(g.colorWrite=this.colorWrite),this.stencilWriteMask!==255&&(g.stencilWriteMask=this.stencilWriteMask),this.stencilFunc!==us&&(g.stencilFunc=this.stencilFunc),this.stencilRef!==0&&(g.stencilRef=this.stencilRef),this.stencilFuncMask!==255&&(g.stencilFuncMask=this.stencilFuncMask),this.stencilFail!==nB&&(g.stencilFail=this.stencilFail),this.stencilZFail!==nB&&(g.stencilZFail=this.stencilZFail),this.stencilZPass!==nB&&(g.stencilZPass=this.stencilZPass),this.stencilWrite===!0&&(g.stencilWrite=this.stencilWrite),this.rotation!==void 0&&this.rotation!==0&&(g.rotation=this.rotation),this.polygonOffset===!0&&(g.polygonOffset=!0),this.polygonOffsetFactor!==0&&(g.polygonOffsetFactor=this.polygonOffsetFactor),this.polygonOffsetUnits!==0&&(g.polygonOffsetUnits=this.polygonOffsetUnits),this.linewidth!==void 0&&this.linewidth!==1&&(g.linewidth=this.linewidth),this.dashSize!==void 0&&(g.dashSize=this.dashSize),this.gapSize!==void 0&&(g.gapSize=this.gapSize),this.scale!==void 0&&(g.scale=this.scale),this.dithering===!0&&(g.dithering=!0),this.alphaTest>0&&(g.alphaTest=this.alphaTest),this.alphaHash===!0&&(g.alphaHash=!0),this.alphaToCoverage===!0&&(g.alphaToCoverage=!0),this.premultipliedAlpha===!0&&(g.premultipliedAlpha=!0),this.forceSinglePass===!0&&(g.forceSinglePass=!0),this.wireframe===!0&&(g.wireframe=!0),this.wireframeLinewidth>1&&(g.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!=="round"&&(g.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!=="round"&&(g.wireframeLinejoin=this.wireframeLinejoin),this.flatShading===!0&&(g.flatShading=!0),this.visible===!1&&(g.visible=!1),this.toneMapped===!1&&(g.toneMapped=!1),this.fog===!1&&(g.fog=!1),Object.keys(this.userData).length>0&&(g.userData=this.userData);function C(Q){let i=[];for(let E in Q){let o=Q[E];delete o.metadata,i.push(o)}return i}if(I){let Q=C(A.textures),i=C(A.images);Q.length>0&&(g.textures=Q),i.length>0&&(g.images=i)}return g}clone(){return new this.constructor().copy(this)}copy(A){this.name=A.name,this.blending=A.blending,this.side=A.side,this.vertexColors=A.vertexColors,this.opacity=A.opacity,this.transparent=A.transparent,this.blendSrc=A.blendSrc,this.blendDst=A.blendDst,this.blendEquation=A.blendEquation,this.blendSrcAlpha=A.blendSrcAlpha,this.blendDstAlpha=A.blendDstAlpha,this.blendEquationAlpha=A.blendEquationAlpha,this.blendColor.copy(A.blendColor),this.blendAlpha=A.blendAlpha,this.depthFunc=A.depthFunc,this.depthTest=A.depthTest,this.depthWrite=A.depthWrite,this.stencilWriteMask=A.stencilWriteMask,this.stencilFunc=A.stencilFunc,this.stencilRef=A.stencilRef,this.stencilFuncMask=A.stencilFuncMask,this.stencilFail=A.stencilFail,this.stencilZFail=A.stencilZFail,this.stencilZPass=A.stencilZPass,this.stencilWrite=A.stencilWrite;let I=A.clippingPlanes,g=null;if(I!==null){let C=I.length;g=new Array(C);for(let Q=0;Q!==C;++Q)g[Q]=I[Q].clone()}return this.clippingPlanes=g,this.clipIntersection=A.clipIntersection,this.clipShadows=A.clipShadows,this.shadowSide=A.shadowSide,this.colorWrite=A.colorWrite,this.precision=A.precision,this.polygonOffset=A.polygonOffset,this.polygonOffsetFactor=A.polygonOffsetFactor,this.polygonOffsetUnits=A.polygonOffsetUnits,this.dithering=A.dithering,this.alphaTest=A.alphaTest,this.alphaHash=A.alphaHash,this.alphaToCoverage=A.alphaToCoverage,this.premultipliedAlpha=A.premultipliedAlpha,this.forceSinglePass=A.forceSinglePass,this.visible=A.visible,this.toneMapped=A.toneMapped,this.userData=JSON.parse(JSON.stringify(A.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(A){A===!0&&this.version++}},Kg=class extends hg{constructor(A){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new fA(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new rg,this.combine=_s,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(A)}copy(A){return super.copy(A),this.color.copy(A.color),this.map=A.map,this.lightMap=A.lightMap,this.lightMapIntensity=A.lightMapIntensity,this.aoMap=A.aoMap,this.aoMapIntensity=A.aoMapIntensity,this.specularMap=A.specularMap,this.alphaMap=A.alphaMap,this.envMap=A.envMap,this.envMapRotation.copy(A.envMapRotation),this.combine=A.combine,this.reflectivity=A.reflectivity,this.refractionRatio=A.refractionRatio,this.wireframe=A.wireframe,this.wireframeLinewidth=A.wireframeLinewidth,this.wireframeLinecap=A.wireframeLinecap,this.wireframeLinejoin=A.wireframeLinejoin,this.fog=A.fog,this}};var xI=new f,po=new WA,Jc=0,bI=class{constructor(A,I,g=!1){if(Array.isArray(A))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:Jc++}),this.name="",this.array=A,this.itemSize=I,this.count=A!==void 0?A.length/I:0,this.normalized=g,this.usage=Vo,this.updateRanges=[],this.gpuType=qg,this.version=0}onUploadCallback(){}set needsUpdate(A){A===!0&&this.version++}setUsage(A){return this.usage=A,this}addUpdateRange(A,I){this.updateRanges.push({start:A,count:I})}clearUpdateRanges(){this.updateRanges.length=0}copy(A){return this.name=A.name,this.array=new A.array.constructor(A.array),this.itemSize=A.itemSize,this.count=A.count,this.normalized=A.normalized,this.usage=A.usage,this.gpuType=A.gpuType,this}copyAt(A,I,g){A*=this.itemSize,g*=I.itemSize;for(let C=0,Q=this.itemSize;C<Q;C++)this.array[A+C]=I.array[g+C];return this}copyArray(A){return this.array.set(A),this}applyMatrix3(A){if(this.itemSize===2)for(let I=0,g=this.count;I<g;I++)po.fromBufferAttribute(this,I),po.applyMatrix3(A),this.setXY(I,po.x,po.y);else if(this.itemSize===3)for(let I=0,g=this.count;I<g;I++)xI.fromBufferAttribute(this,I),xI.applyMatrix3(A),this.setXYZ(I,xI.x,xI.y,xI.z);return this}applyMatrix4(A){for(let I=0,g=this.count;I<g;I++)xI.fromBufferAttribute(this,I),xI.applyMatrix4(A),this.setXYZ(I,xI.x,xI.y,xI.z);return this}applyNormalMatrix(A){for(let I=0,g=this.count;I<g;I++)xI.fromBufferAttribute(this,I),xI.applyNormalMatrix(A),this.setXYZ(I,xI.x,xI.y,xI.z);return this}transformDirection(A){for(let I=0,g=this.count;I<g;I++)xI.fromBufferAttribute(this,I),xI.transformDirection(A),this.setXYZ(I,xI.x,xI.y,xI.z);return this}set(A,I=0){return this.array.set(A,I),this}getComponent(A,I){let g=this.array[A*this.itemSize+I];return this.normalized&&(g=Pg(g,this.array)),g}setComponent(A,I,g){return this.normalized&&(g=DI(g,this.array)),this.array[A*this.itemSize+I]=g,this}getX(A){let I=this.array[A*this.itemSize];return this.normalized&&(I=Pg(I,this.array)),I}setX(A,I){return this.normalized&&(I=DI(I,this.array)),this.array[A*this.itemSize]=I,this}getY(A){let I=this.array[A*this.itemSize+1];return this.normalized&&(I=Pg(I,this.array)),I}setY(A,I){return this.normalized&&(I=DI(I,this.array)),this.array[A*this.itemSize+1]=I,this}getZ(A){let I=this.array[A*this.itemSize+2];return this.normalized&&(I=Pg(I,this.array)),I}setZ(A,I){return this.normalized&&(I=DI(I,this.array)),this.array[A*this.itemSize+2]=I,this}getW(A){let I=this.array[A*this.itemSize+3];return this.normalized&&(I=Pg(I,this.array)),I}setW(A,I){return this.normalized&&(I=DI(I,this.array)),this.array[A*this.itemSize+3]=I,this}setXY(A,I,g){return A*=this.itemSize,this.normalized&&(I=DI(I,this.array),g=DI(g,this.array)),this.array[A+0]=I,this.array[A+1]=g,this}setXYZ(A,I,g,C){return A*=this.itemSize,this.normalized&&(I=DI(I,this.array),g=DI(g,this.array),C=DI(C,this.array)),this.array[A+0]=I,this.array[A+1]=g,this.array[A+2]=C,this}setXYZW(A,I,g,C,Q){return A*=this.itemSize,this.normalized&&(I=DI(I,this.array),g=DI(g,this.array),C=DI(C,this.array),Q=DI(Q,this.array)),this.array[A+0]=I,this.array[A+1]=g,this.array[A+2]=C,this.array[A+3]=Q,this}onUpload(A){return this.onUploadCallback=A,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let A={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return this.name!==""&&(A.name=this.name),this.usage!==Vo&&(A.usage=this.usage),A}};var xi=class extends bI{constructor(A,I,g){super(new Uint16Array(A),I,g)}};var bi=class extends bI{constructor(A,I,g){super(new Uint32Array(A),I,g)}};var yI=class extends bI{constructor(A,I,g){super(new Float32Array(A),I,g)}},pc=0,ug=new YA,ks=new FI,gQ=new f,kg=new sg,Ji=new sg,zI=new f,vI=class B extends BC{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:pc++}),this.uuid=jg(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={}}getIndex(){return this.index}setIndex(A){return Array.isArray(A)?this.index=new(Ba(A)?bi:xi)(A,1):this.index=A,this}setIndirect(A){return this.indirect=A,this}getIndirect(){return this.indirect}getAttribute(A){return this.attributes[A]}setAttribute(A,I){return this.attributes[A]=I,this}deleteAttribute(A){return delete this.attributes[A],this}hasAttribute(A){return this.attributes[A]!==void 0}addGroup(A,I,g=0){this.groups.push({start:A,count:I,materialIndex:g})}clearGroups(){this.groups=[]}setDrawRange(A,I){this.drawRange.start=A,this.drawRange.count=I}applyMatrix4(A){let I=this.attributes.position;I!==void 0&&(I.applyMatrix4(A),I.needsUpdate=!0);let g=this.attributes.normal;if(g!==void 0){let Q=new _A().getNormalMatrix(A);g.applyNormalMatrix(Q),g.needsUpdate=!0}let C=this.attributes.tangent;return C!==void 0&&(C.transformDirection(A),C.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this}applyQuaternion(A){return ug.makeRotationFromQuaternion(A),this.applyMatrix4(ug),this}rotateX(A){return ug.makeRotationX(A),this.applyMatrix4(ug),this}rotateY(A){return ug.makeRotationY(A),this.applyMatrix4(ug),this}rotateZ(A){return ug.makeRotationZ(A),this.applyMatrix4(ug),this}translate(A,I,g){return ug.makeTranslation(A,I,g),this.applyMatrix4(ug),this}scale(A,I,g){return ug.makeScale(A,I,g),this.applyMatrix4(ug),this}lookAt(A){return ks.lookAt(A),ks.updateMatrix(),this.applyMatrix4(ks.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(gQ).negate(),this.translate(gQ.x,gQ.y,gQ.z),this}setFromPoints(A){let I=this.getAttribute("position");if(I===void 0){let g=[];for(let C=0,Q=A.length;C<Q;C++){let i=A[C];g.push(i.x,i.y,i.z||0)}this.setAttribute("position",new yI(g,3))}else{let g=Math.min(A.length,I.count);for(let C=0;C<g;C++){let Q=A[C];I.setXYZ(C,Q.x,Q.y,Q.z||0)}A.length>I.count&&console.warn("THREE.BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),I.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new sg);let A=this.attributes.position,I=this.morphAttributes.position;if(A&&A.isGLBufferAttribute){console.error("THREE.BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new f(-1/0,-1/0,-1/0),new f(1/0,1/0,1/0));return}if(A!==void 0){if(this.boundingBox.setFromBufferAttribute(A),I)for(let g=0,C=I.length;g<C;g++){let Q=I[g];kg.setFromBufferAttribute(Q),this.morphTargetsRelative?(zI.addVectors(this.boundingBox.min,kg.min),this.boundingBox.expandByPoint(zI),zI.addVectors(this.boundingBox.max,kg.max),this.boundingBox.expandByPoint(zI)):(this.boundingBox.expandByPoint(kg.min),this.boundingBox.expandByPoint(kg.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&console.error('THREE.BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new Dg);let A=this.attributes.position,I=this.morphAttributes.position;if(A&&A.isGLBufferAttribute){console.error("THREE.BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new f,1/0);return}if(A){let g=this.boundingSphere.center;if(kg.setFromBufferAttribute(A),I)for(let Q=0,i=I.length;Q<i;Q++){let E=I[Q];Ji.setFromBufferAttribute(E),this.morphTargetsRelative?(zI.addVectors(kg.min,Ji.min),kg.expandByPoint(zI),zI.addVectors(kg.max,Ji.max),kg.expandByPoint(zI)):(kg.expandByPoint(Ji.min),kg.expandByPoint(Ji.max))}kg.getCenter(g);let C=0;for(let Q=0,i=A.count;Q<i;Q++)zI.fromBufferAttribute(A,Q),C=Math.max(C,g.distanceToSquared(zI));if(I)for(let Q=0,i=I.length;Q<i;Q++){let E=I[Q],o=this.morphTargetsRelative;for(let t=0,e=E.count;t<e;t++)zI.fromBufferAttribute(E,t),o&&(gQ.fromBufferAttribute(A,t),zI.add(gQ)),C=Math.max(C,g.distanceToSquared(zI))}this.boundingSphere.radius=Math.sqrt(C),isNaN(this.boundingSphere.radius)&&console.error('THREE.BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let A=this.index,I=this.attributes;if(A===null||I.position===void 0||I.normal===void 0||I.uv===void 0){console.error("THREE.BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let g=I.position,C=I.normal,Q=I.uv;this.hasAttribute("tangent")===!1&&this.setAttribute("tangent",new bI(new Float32Array(4*g.count),4));let i=this.getAttribute("tangent"),E=[],o=[];for(let d=0;d<g.count;d++)E[d]=new f,o[d]=new f;let t=new f,e=new f,s=new f,a=new WA,n=new WA,c=new WA,w=new f,h=new f;function r(d,M,G){t.fromBufferAttribute(g,d),e.fromBufferAttribute(g,M),s.fromBufferAttribute(g,G),a.fromBufferAttribute(Q,d),n.fromBufferAttribute(Q,M),c.fromBufferAttribute(Q,G),e.sub(t),s.sub(t),n.sub(a),c.sub(a);let u=1/(n.x*c.y-c.x*n.y);isFinite(u)&&(w.copy(e).multiplyScalar(c.y).addScaledVector(s,-n.y).multiplyScalar(u),h.copy(s).multiplyScalar(n.x).addScaledVector(e,-c.x).multiplyScalar(u),E[d].add(w),E[M].add(w),E[G].add(w),o[d].add(h),o[M].add(h),o[G].add(h))}let k=this.groups;k.length===0&&(k=[{start:0,count:A.count}]);for(let d=0,M=k.length;d<M;++d){let G=k[d],u=G.start,m=G.count;for(let O=u,v=u+m;O<v;O+=3)r(A.getX(O+0),A.getX(O+1),A.getX(O+2))}let l=new f,S=new f,U=new f,N=new f;function p(d){U.fromBufferAttribute(C,d),N.copy(U);let M=E[d];l.copy(M),l.sub(U.multiplyScalar(U.dot(M))).normalize(),S.crossVectors(N,M);let u=S.dot(o[d])<0?-1:1;i.setXYZW(d,l.x,l.y,l.z,u)}for(let d=0,M=k.length;d<M;++d){let G=k[d],u=G.start,m=G.count;for(let O=u,v=u+m;O<v;O+=3)p(A.getX(O+0)),p(A.getX(O+1)),p(A.getX(O+2))}}computeVertexNormals(){let A=this.index,I=this.getAttribute("position");if(I!==void 0){let g=this.getAttribute("normal");if(g===void 0)g=new bI(new Float32Array(I.count*3),3),this.setAttribute("normal",g);else for(let a=0,n=g.count;a<n;a++)g.setXYZ(a,0,0,0);let C=new f,Q=new f,i=new f,E=new f,o=new f,t=new f,e=new f,s=new f;if(A)for(let a=0,n=A.count;a<n;a+=3){let c=A.getX(a+0),w=A.getX(a+1),h=A.getX(a+2);C.fromBufferAttribute(I,c),Q.fromBufferAttribute(I,w),i.fromBufferAttribute(I,h),e.subVectors(i,Q),s.subVectors(C,Q),e.cross(s),E.fromBufferAttribute(g,c),o.fromBufferAttribute(g,w),t.fromBufferAttribute(g,h),E.add(e),o.add(e),t.add(e),g.setXYZ(c,E.x,E.y,E.z),g.setXYZ(w,o.x,o.y,o.z),g.setXYZ(h,t.x,t.y,t.z)}else for(let a=0,n=I.count;a<n;a+=3)C.fromBufferAttribute(I,a+0),Q.fromBufferAttribute(I,a+1),i.fromBufferAttribute(I,a+2),e.subVectors(i,Q),s.subVectors(C,Q),e.cross(s),g.setXYZ(a+0,e.x,e.y,e.z),g.setXYZ(a+1,e.x,e.y,e.z),g.setXYZ(a+2,e.x,e.y,e.z);this.normalizeNormals(),g.needsUpdate=!0}}normalizeNormals(){let A=this.attributes.normal;for(let I=0,g=A.count;I<g;I++)zI.fromBufferAttribute(A,I),zI.normalize(),A.setXYZ(I,zI.x,zI.y,zI.z)}toNonIndexed(){function A(E,o){let t=E.array,e=E.itemSize,s=E.normalized,a=new t.constructor(o.length*e),n=0,c=0;for(let w=0,h=o.length;w<h;w++){E.isInterleavedBufferAttribute?n=o[w]*E.data.stride+E.offset:n=o[w]*e;for(let r=0;r<e;r++)a[c++]=t[n++]}return new bI(a,e,s)}if(this.index===null)return console.warn("THREE.BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let I=new B,g=this.index.array,C=this.attributes;for(let E in C){let o=C[E],t=A(o,g);I.setAttribute(E,t)}let Q=this.morphAttributes;for(let E in Q){let o=[],t=Q[E];for(let e=0,s=t.length;e<s;e++){let a=t[e],n=A(a,g);o.push(n)}I.morphAttributes[E]=o}I.morphTargetsRelative=this.morphTargetsRelative;let i=this.groups;for(let E=0,o=i.length;E<o;E++){let t=i[E];I.addGroup(t.start,t.count,t.materialIndex)}return I}toJSON(){let A={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(A.uuid=this.uuid,A.type=this.type,this.name!==""&&(A.name=this.name),Object.keys(this.userData).length>0&&(A.userData=this.userData),this.parameters!==void 0){let o=this.parameters;for(let t in o)o[t]!==void 0&&(A[t]=o[t]);return A}A.data={attributes:{}};let I=this.index;I!==null&&(A.data.index={type:I.array.constructor.name,array:Array.prototype.slice.call(I.array)});let g=this.attributes;for(let o in g){let t=g[o];A.data.attributes[o]=t.toJSON(A.data)}let C={},Q=!1;for(let o in this.morphAttributes){let t=this.morphAttributes[o],e=[];for(let s=0,a=t.length;s<a;s++){let n=t[s];e.push(n.toJSON(A.data))}e.length>0&&(C[o]=e,Q=!0)}Q&&(A.data.morphAttributes=C,A.data.morphTargetsRelative=this.morphTargetsRelative);let i=this.groups;i.length>0&&(A.data.groups=JSON.parse(JSON.stringify(i)));let E=this.boundingSphere;return E!==null&&(A.data.boundingSphere=E.toJSON()),A}clone(){return new this.constructor().copy(this)}copy(A){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let I={};this.name=A.name;let g=A.index;g!==null&&this.setIndex(g.clone());let C=A.attributes;for(let t in C){let e=C[t];this.setAttribute(t,e.clone(I))}let Q=A.morphAttributes;for(let t in Q){let e=[],s=Q[t];for(let a=0,n=s.length;a<n;a++)e.push(s[a].clone(I));this.morphAttributes[t]=e}this.morphTargetsRelative=A.morphTargetsRelative;let i=A.groups;for(let t=0,e=i.length;t<e;t++){let s=i[t];this.addGroup(s.start,s.count,s.materialIndex)}let E=A.boundingBox;E!==null&&(this.boundingBox=E.clone());let o=A.boundingSphere;return o!==null&&(this.boundingSphere=o.clone()),this.drawRange.start=A.drawRange.start,this.drawRange.count=A.drawRange.count,this.userData=A.userData,this}dispose(){this.dispatchEvent({type:"dispose"})}},hD=new YA,sB=new yB,Ro=new Dg,cD=new f,uo=new f,fo=new f,Yo=new f,Ms=new f,qo=new f,wD=new f,Lo=new f,OI=class extends FI{constructor(A=new vI,I=new Kg){super(),this.isMesh=!0,this.type="Mesh",this.geometry=A,this.material=I,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(A,I){return super.copy(A,I),A.morphTargetInfluences!==void 0&&(this.morphTargetInfluences=A.morphTargetInfluences.slice()),A.morphTargetDictionary!==void 0&&(this.morphTargetDictionary=Object.assign({},A.morphTargetDictionary)),this.material=Array.isArray(A.material)?A.material.slice():A.material,this.geometry=A.geometry,this}updateMorphTargets(){let I=this.geometry.morphAttributes,g=Object.keys(I);if(g.length>0){let C=I[g[0]];if(C!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let Q=0,i=C.length;Q<i;Q++){let E=C[Q].name||String(Q);this.morphTargetInfluences.push(0),this.morphTargetDictionary[E]=Q}}}}getVertexPosition(A,I){let g=this.geometry,C=g.attributes.position,Q=g.morphAttributes.position,i=g.morphTargetsRelative;I.fromBufferAttribute(C,A);let E=this.morphTargetInfluences;if(Q&&E){qo.set(0,0,0);for(let o=0,t=Q.length;o<t;o++){let e=E[o],s=Q[o];e!==0&&(Ms.fromBufferAttribute(s,A),i?qo.addScaledVector(Ms,e):qo.addScaledVector(Ms.sub(I),e))}I.add(qo)}return I}raycast(A,I){let g=this.geometry,C=this.material,Q=this.matrixWorld;C!==void 0&&(g.boundingSphere===null&&g.computeBoundingSphere(),Ro.copy(g.boundingSphere),Ro.applyMatrix4(Q),sB.copy(A.ray).recast(A.near),!(Ro.containsPoint(sB.origin)===!1&&(sB.intersectSphere(Ro,cD)===null||sB.origin.distanceToSquared(cD)>(A.far-A.near)**2))&&(hD.copy(Q).invert(),sB.copy(A.ray).applyMatrix4(hD),!(g.boundingBox!==null&&sB.intersectsBox(g.boundingBox)===!1)&&this._computeIntersections(A,I,sB)))}_computeIntersections(A,I,g){let C,Q=this.geometry,i=this.material,E=Q.index,o=Q.attributes.position,t=Q.attributes.uv,e=Q.attributes.uv1,s=Q.attributes.normal,a=Q.groups,n=Q.drawRange;if(E!==null)if(Array.isArray(i))for(let c=0,w=a.length;c<w;c++){let h=a[c],r=i[h.materialIndex],k=Math.max(h.start,n.start),l=Math.min(E.count,Math.min(h.start+h.count,n.start+n.count));for(let S=k,U=l;S<U;S+=3){let N=E.getX(S),p=E.getX(S+1),d=E.getX(S+2);C=mo(this,r,A,g,t,e,s,N,p,d),C&&(C.faceIndex=Math.floor(S/3),C.face.materialIndex=h.materialIndex,I.push(C))}}else{let c=Math.max(0,n.start),w=Math.min(E.count,n.start+n.count);for(let h=c,r=w;h<r;h+=3){let k=E.getX(h),l=E.getX(h+1),S=E.getX(h+2);C=mo(this,i,A,g,t,e,s,k,l,S),C&&(C.faceIndex=Math.floor(h/3),I.push(C))}}else if(o!==void 0)if(Array.isArray(i))for(let c=0,w=a.length;c<w;c++){let h=a[c],r=i[h.materialIndex],k=Math.max(h.start,n.start),l=Math.min(o.count,Math.min(h.start+h.count,n.start+n.count));for(let S=k,U=l;S<U;S+=3){let N=S,p=S+1,d=S+2;C=mo(this,r,A,g,t,e,s,N,p,d),C&&(C.faceIndex=Math.floor(S/3),C.face.materialIndex=h.materialIndex,I.push(C))}}else{let c=Math.max(0,n.start),w=Math.min(o.count,n.start+n.count);for(let h=c,r=w;h<r;h+=3){let k=h,l=h+1,S=h+2;C=mo(this,i,A,g,t,e,s,k,l,S),C&&(C.faceIndex=Math.floor(h/3),I.push(C))}}}};function Rc(B,A,I,g,C,Q,i,E){let o;if(A.side===ag?o=g.intersectTriangle(i,Q,C,!0,E):o=g.intersectTriangle(C,Q,i,A.side===Vg,E),o===null)return null;Lo.copy(E),Lo.applyMatrix4(B.matrixWorld);let t=I.ray.origin.distanceTo(Lo);return t<I.near||t>I.far?null:{distance:t,point:Lo.clone(),object:B}}function mo(B,A,I,g,C,Q,i,E,o,t){B.getVertexPosition(E,uo),B.getVertexPosition(o,fo),B.getVertexPosition(t,Yo);let e=Rc(B,A,I,g,uo,fo,Yo,wD);if(e){let s=new f;vC.getBarycoord(wD,uo,fo,Yo,s),C&&(e.uv=vC.getInterpolatedAttribute(C,E,o,t,s,new WA)),Q&&(e.uv1=vC.getInterpolatedAttribute(Q,E,o,t,s,new WA)),i&&(e.normal=vC.getInterpolatedAttribute(i,E,o,t,s,new f),e.normal.dot(g.direction)>0&&e.normal.multiplyScalar(-1));let a={a:E,b:o,c:t,normal:new f,materialIndex:0};vC.getNormal(uo,fo,Yo,a.normal),e.face=a,e.barycoord=s}return e}var jC=class B extends vI{constructor(A=1,I=1,g=1,C=1,Q=1,i=1){super(),this.type="BoxGeometry",this.parameters={width:A,height:I,depth:g,widthSegments:C,heightSegments:Q,depthSegments:i};let E=this;C=Math.floor(C),Q=Math.floor(Q),i=Math.floor(i);let o=[],t=[],e=[],s=[],a=0,n=0;c("z","y","x",-1,-1,g,I,A,i,Q,0),c("z","y","x",1,-1,g,I,-A,i,Q,1),c("x","z","y",1,1,A,g,I,C,i,2),c("x","z","y",1,-1,A,g,-I,C,i,3),c("x","y","z",1,-1,A,I,g,C,Q,4),c("x","y","z",-1,-1,A,I,-g,C,Q,5),this.setIndex(o),this.setAttribute("position",new yI(t,3)),this.setAttribute("normal",new yI(e,3)),this.setAttribute("uv",new yI(s,2));function c(w,h,r,k,l,S,U,N,p,d,M){let G=S/p,u=U/d,m=S/2,O=U/2,v=N/2,X=p+1,j=d+1,iA=0,P=0,eA=new f;for(let wA=0;wA<j;wA++){let FA=wA*u-O;for(let XA=0;XA<X;XA++){let hA=XA*G-m;eA[w]=hA*k,eA[h]=FA*l,eA[r]=v,t.push(eA.x,eA.y,eA.z),eA[w]=0,eA[h]=0,eA[r]=N>0?1:-1,e.push(eA.x,eA.y,eA.z),s.push(XA/p),s.push(1-wA/d),iA+=1}}for(let wA=0;wA<d;wA++)for(let FA=0;FA<p;FA++){let XA=a+FA+X*wA,hA=a+FA+X*(wA+1),JA=a+(FA+1)+X*(wA+1),MA=a+(FA+1)+X*wA;o.push(XA,hA,MA),o.push(hA,JA,MA),P+=6}E.addGroup(n,P,M),n+=P,a+=iA}}copy(A){return super.copy(A),this.parameters=Object.assign({},A.parameters),this}static fromJSON(A){return new B(A.width,A.height,A.depth,A.widthSegments,A.heightSegments,A.depthSegments)}};function RB(B){let A={};for(let I in B){A[I]={};for(let g in B[I]){let C=B[I][g];C&&(C.isColor||C.isMatrix3||C.isMatrix4||C.isVector2||C.isVector3||C.isVector4||C.isTexture||C.isQuaternion)?C.isRenderTargetTexture?(console.warn("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),A[I][g]=null):A[I][g]=C.clone():Array.isArray(C)?A[I][g]=C.slice():A[I][g]=C}}return A}function ig(B){let A={};for(let I=0;I<B.length;I++){let g=RB(B[I]);for(let C in g)A[C]=g[C]}return A}function dc(B){let A=[];for(let I=0;I<B.length;I++)A.push(B[I].clone());return A}function Qa(B){let A=B.getRenderTarget();return A===null?B.outputColorSpace:A.isXRRenderTarget===!0?A.texture.colorSpace:QI.workingColorSpace}var ur={clone:RB,merge:ig},uc=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,fc=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Ug=class extends hg{constructor(A){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=uc,this.fragmentShader=fc,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,A!==void 0&&this.setValues(A)}copy(A){return super.copy(A),this.fragmentShader=A.fragmentShader,this.vertexShader=A.vertexShader,this.uniforms=RB(A.uniforms),this.uniformsGroups=dc(A.uniformsGroups),this.defines=Object.assign({},A.defines),this.wireframe=A.wireframe,this.wireframeLinewidth=A.wireframeLinewidth,this.fog=A.fog,this.lights=A.lights,this.clipping=A.clipping,this.extensions=Object.assign({},A.extensions),this.glslVersion=A.glslVersion,this}toJSON(A){let I=super.toJSON(A);I.glslVersion=this.glslVersion,I.uniforms={};for(let C in this.uniforms){let i=this.uniforms[C].value;i&&i.isTexture?I.uniforms[C]={type:"t",value:i.toJSON(A).uuid}:i&&i.isColor?I.uniforms[C]={type:"c",value:i.getHex()}:i&&i.isVector2?I.uniforms[C]={type:"v2",value:i.toArray()}:i&&i.isVector3?I.uniforms[C]={type:"v3",value:i.toArray()}:i&&i.isVector4?I.uniforms[C]={type:"v4",value:i.toArray()}:i&&i.isMatrix3?I.uniforms[C]={type:"m3",value:i.toArray()}:i&&i.isMatrix4?I.uniforms[C]={type:"m4",value:i.toArray()}:I.uniforms[C]={value:i}}Object.keys(this.defines).length>0&&(I.defines=this.defines),I.vertexShader=this.vertexShader,I.fragmentShader=this.fragmentShader,I.lights=this.lights,I.clipping=this.clipping;let g={};for(let C in this.extensions)this.extensions[C]===!0&&(g[C]=!0);return Object.keys(g).length>0&&(I.extensions=g),I}},GB=class extends FI{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new YA,this.projectionMatrix=new YA,this.projectionMatrixInverse=new YA,this.coordinateSystem=Wg,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(A,I){return super.copy(A,I),this.matrixWorldInverse.copy(A.matrixWorldInverse),this.projectionMatrix.copy(A.projectionMatrix),this.projectionMatrixInverse.copy(A.projectionMatrixInverse),this.coordinateSystem=A.coordinateSystem,this}getWorldDirection(A){return super.getWorldDirection(A).negate()}updateMatrixWorld(A){super.updateMatrixWorld(A),this.matrixWorldInverse.copy(this.matrixWorld).invert()}updateWorldMatrix(A,I){super.updateWorldMatrix(A,I),this.matrixWorldInverse.copy(this.matrixWorld).invert()}clone(){return new this.constructor().copy(this)}},ZC=new f,SD=new WA,lD=new WA,$I=class extends GB{constructor(A=50,I=1,g=.1,C=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=A,this.zoom=1,this.near=g,this.far=C,this.focus=10,this.aspect=I,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(A,I){return super.copy(A,I),this.fov=A.fov,this.zoom=A.zoom,this.near=A.near,this.far=A.far,this.focus=A.focus,this.aspect=A.aspect,this.view=A.view===null?null:Object.assign({},A.view),this.filmGauge=A.filmGauge,this.filmOffset=A.filmOffset,this}setFocalLength(A){let I=.5*this.getFilmHeight()/A;this.fov=lB*2*Math.atan(I),this.updateProjectionMatrix()}getFocalLength(){let A=Math.tan(fi*.5*this.fov);return .5*this.getFilmHeight()/A}getEffectiveFOV(){return lB*2*Math.atan(Math.tan(fi*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(A,I,g){ZC.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),I.set(ZC.x,ZC.y).multiplyScalar(-A/ZC.z),ZC.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),g.set(ZC.x,ZC.y).multiplyScalar(-A/ZC.z)}getViewSize(A,I){return this.getViewBounds(A,SD,lD),I.subVectors(lD,SD)}setViewOffset(A,I,g,C,Q,i){this.aspect=A/I,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=A,this.view.fullHeight=I,this.view.offsetX=g,this.view.offsetY=C,this.view.width=Q,this.view.height=i,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let A=this.near,I=A*Math.tan(fi*.5*this.fov)/this.zoom,g=2*I,C=this.aspect*g,Q=-.5*C,i=this.view;if(this.view!==null&&this.view.enabled){let o=i.fullWidth,t=i.fullHeight;Q+=i.offsetX*C/o,I-=i.offsetY*g/t,C*=i.width/o,g*=i.height/t}let E=this.filmOffset;E!==0&&(Q+=A*E/this.getFilmWidth()),this.projectionMatrix.makePerspective(Q,Q+C,I,I-g,A,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(A){let I=super.toJSON(A);return I.object.fov=this.fov,I.object.zoom=this.zoom,I.object.near=this.near,I.object.far=this.far,I.object.focus=this.focus,I.object.aspect=this.aspect,this.view!==null&&(I.object.view=Object.assign({},this.view)),I.object.filmGauge=this.filmGauge,I.object.filmOffset=this.filmOffset,I}},CQ=-90,BQ=1,At=class extends FI{constructor(A,I,g){super(),this.type="CubeCamera",this.renderTarget=g,this.coordinateSystem=null,this.activeMipmapLevel=0;let C=new $I(CQ,BQ,A,I);C.layers=this.layers,this.add(C);let Q=new $I(CQ,BQ,A,I);Q.layers=this.layers,this.add(Q);let i=new $I(CQ,BQ,A,I);i.layers=this.layers,this.add(i);let E=new $I(CQ,BQ,A,I);E.layers=this.layers,this.add(E);let o=new $I(CQ,BQ,A,I);o.layers=this.layers,this.add(o);let t=new $I(CQ,BQ,A,I);t.layers=this.layers,this.add(t)}updateCoordinateSystem(){let A=this.coordinateSystem,I=this.children.concat(),[g,C,Q,i,E,o]=I;for(let t of I)this.remove(t);if(A===Wg)g.up.set(0,1,0),g.lookAt(1,0,0),C.up.set(0,1,0),C.lookAt(-1,0,0),Q.up.set(0,0,-1),Q.lookAt(0,1,0),i.up.set(0,0,1),i.lookAt(0,-1,0),E.up.set(0,1,0),E.lookAt(0,0,1),o.up.set(0,1,0),o.lookAt(0,0,-1);else if(A===mi)g.up.set(0,-1,0),g.lookAt(-1,0,0),C.up.set(0,-1,0),C.lookAt(1,0,0),Q.up.set(0,0,1),Q.lookAt(0,1,0),i.up.set(0,0,-1),i.lookAt(0,-1,0),E.up.set(0,-1,0),E.lookAt(0,0,1),o.up.set(0,-1,0),o.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+A);for(let t of I)this.add(t),t.updateMatrixWorld()}update(A,I){this.parent===null&&this.updateMatrixWorld();let{renderTarget:g,activeMipmapLevel:C}=this;this.coordinateSystem!==A.coordinateSystem&&(this.coordinateSystem=A.coordinateSystem,this.updateCoordinateSystem());let[Q,i,E,o,t,e]=this.children,s=A.getRenderTarget(),a=A.getActiveCubeFace(),n=A.getActiveMipmapLevel(),c=A.xr.enabled;A.xr.enabled=!1;let w=g.texture.generateMipmaps;g.texture.generateMipmaps=!1,A.setRenderTarget(g,0,C),A.render(I,Q),A.setRenderTarget(g,1,C),A.render(I,i),A.setRenderTarget(g,2,C),A.render(I,E),A.setRenderTarget(g,3,C),A.render(I,o),A.setRenderTarget(g,4,C),A.render(I,t),g.texture.generateMipmaps=w,A.setRenderTarget(g,5,C),A.render(I,e),A.setRenderTarget(s,a,n),A.xr.enabled=c,g.texture.needsPMREMUpdate=!0}},Oi=class extends ZI{constructor(A=[],I=FB,g,C,Q,i,E,o,t,e){super(A,I,g,C,Q,i,E,o,t,e),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(A){this.image=A}},It=class extends fg{constructor(A=1,I={}){super(A,A,I),this.isWebGLCubeRenderTarget=!0;let g={width:A,height:A,depth:1},C=[g,g,g,g,g,g];this.texture=new Oi(C),this._setTextureOptions(I),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(A,I){this.texture.type=I.type,this.texture.colorSpace=I.colorSpace,this.texture.generateMipmaps=I.generateMipmaps,this.texture.minFilter=I.minFilter,this.texture.magFilter=I.magFilter;let g={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},C=new jC(5,5,5),Q=new Ug({name:"CubemapFromEquirect",uniforms:RB(g.uniforms),vertexShader:g.vertexShader,fragmentShader:g.fragmentShader,side:ag,blending:YC});Q.uniforms.tEquirect.value=I;let i=new OI(C,Q),E=I.minFilter;return I.minFilter===Xg&&(I.minFilter=eg),new At(1,10,this).update(A,i),I.minFilter=E,i.geometry.dispose(),i.material.dispose(),this}clear(A,I=!0,g=!0,C=!0){let Q=A.getRenderTarget();for(let i=0;i<6;i++)A.setRenderTarget(this,i),A.clear(I,g,C);A.setRenderTarget(Q)}},Mg=class extends FI{constructor(){super(),this.isGroup=!0,this.type="Group"}},Yc={type:"move"},nQ=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new Mg,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new Mg,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new f,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new f),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new Mg,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new f,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new f),this._grip}dispatchEvent(A){return this._targetRay!==null&&this._targetRay.dispatchEvent(A),this._grip!==null&&this._grip.dispatchEvent(A),this._hand!==null&&this._hand.dispatchEvent(A),this}connect(A){if(A&&A.hand){let I=this._hand;if(I)for(let g of A.hand.values())this._getHandJoint(I,g)}return this.dispatchEvent({type:"connected",data:A}),this}disconnect(A){return this.dispatchEvent({type:"disconnected",data:A}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(A,I,g){let C=null,Q=null,i=null,E=this._targetRay,o=this._grip,t=this._hand;if(A&&I.session.visibilityState!=="visible-blurred"){if(t&&A.hand){i=!0;for(let w of A.hand.values()){let h=I.getJointPose(w,g),r=this._getHandJoint(t,w);h!==null&&(r.matrix.fromArray(h.transform.matrix),r.matrix.decompose(r.position,r.rotation,r.scale),r.matrixWorldNeedsUpdate=!0,r.jointRadius=h.radius),r.visible=h!==null}let e=t.joints["index-finger-tip"],s=t.joints["thumb-tip"],a=e.position.distanceTo(s.position),n=.02,c=.005;t.inputState.pinching&&a>n+c?(t.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:A.handedness,target:this})):!t.inputState.pinching&&a<=n-c&&(t.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:A.handedness,target:this}))}else o!==null&&A.gripSpace&&(Q=I.getPose(A.gripSpace,g),Q!==null&&(o.matrix.fromArray(Q.transform.matrix),o.matrix.decompose(o.position,o.rotation,o.scale),o.matrixWorldNeedsUpdate=!0,Q.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(Q.linearVelocity)):o.hasLinearVelocity=!1,Q.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(Q.angularVelocity)):o.hasAngularVelocity=!1));E!==null&&(C=I.getPose(A.targetRaySpace,g),C===null&&Q!==null&&(C=Q),C!==null&&(E.matrix.fromArray(C.transform.matrix),E.matrix.decompose(E.position,E.rotation,E.scale),E.matrixWorldNeedsUpdate=!0,C.linearVelocity?(E.hasLinearVelocity=!0,E.linearVelocity.copy(C.linearVelocity)):E.hasLinearVelocity=!1,C.angularVelocity?(E.hasAngularVelocity=!0,E.angularVelocity.copy(C.angularVelocity)):E.hasAngularVelocity=!1,this.dispatchEvent(Yc)))}return E!==null&&(E.visible=C!==null),o!==null&&(o.visible=Q!==null),t!==null&&(t.visible=i!==null),this}_getHandJoint(A,I){if(A.joints[I.jointName]===void 0){let g=new Mg;g.matrixAutoUpdate=!1,g.visible=!1,A.joints[I.jointName]=g,A.add(g)}return A.joints[I.jointName]}};var _i=class B{constructor(A,I=1,g=1e3){this.isFog=!0,this.name="",this.color=new fA(A),this.near=I,this.far=g}clone(){return new B(this.color,this.near,this.far)}toJSON(){return{type:"Fog",name:this.name,color:this.color.getHex(),near:this.near,far:this.far}}},DQ=class extends FI{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new rg,this.environmentIntensity=1,this.environmentRotation=new rg,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(A,I){return super.copy(A,I),A.background!==null&&(this.background=A.background.clone()),A.environment!==null&&(this.environment=A.environment.clone()),A.fog!==null&&(this.fog=A.fog.clone()),this.backgroundBlurriness=A.backgroundBlurriness,this.backgroundIntensity=A.backgroundIntensity,this.backgroundRotation.copy(A.backgroundRotation),this.environmentIntensity=A.environmentIntensity,this.environmentRotation.copy(A.environmentRotation),A.overrideMaterial!==null&&(this.overrideMaterial=A.overrideMaterial.clone()),this.matrixAutoUpdate=A.matrixAutoUpdate,this}toJSON(A){let I=super.toJSON(A);return this.fog!==null&&(I.object.fog=this.fog.toJSON()),this.backgroundBlurriness>0&&(I.object.backgroundBlurriness=this.backgroundBlurriness),this.backgroundIntensity!==1&&(I.object.backgroundIntensity=this.backgroundIntensity),I.object.backgroundRotation=this.backgroundRotation.toArray(),this.environmentIntensity!==1&&(I.object.environmentIntensity=this.environmentIntensity),I.object.environmentRotation=this.environmentRotation.toArray(),I}},rQ=class{constructor(A,I){this.isInterleavedBuffer=!0,this.array=A,this.stride=I,this.count=A!==void 0?A.length/I:0,this.usage=Vo,this.updateRanges=[],this.version=0,this.uuid=jg()}onUploadCallback(){}set needsUpdate(A){A===!0&&this.version++}setUsage(A){return this.usage=A,this}addUpdateRange(A,I){this.updateRanges.push({start:A,count:I})}clearUpdateRanges(){this.updateRanges.length=0}copy(A){return this.array=new A.array.constructor(A.array),this.count=A.count,this.stride=A.stride,this.usage=A.usage,this}copyAt(A,I,g){A*=this.stride,g*=I.stride;for(let C=0,Q=this.stride;C<Q;C++)this.array[A+C]=I.array[g+C];return this}set(A,I=0){return this.array.set(A,I),this}clone(A){A.arrayBuffers===void 0&&(A.arrayBuffers={}),this.array.buffer._uuid===void 0&&(this.array.buffer._uuid=jg()),A.arrayBuffers[this.array.buffer._uuid]===void 0&&(A.arrayBuffers[this.array.buffer._uuid]=this.array.slice(0).buffer);let I=new this.array.constructor(A.arrayBuffers[this.array.buffer._uuid]),g=new this.constructor(I,this.stride);return g.setUsage(this.usage),g}onUpload(A){return this.onUploadCallback=A,this}toJSON(A){return A.arrayBuffers===void 0&&(A.arrayBuffers={}),this.array.buffer._uuid===void 0&&(this.array.buffer._uuid=jg()),A.arrayBuffers[this.array.buffer._uuid]===void 0&&(A.arrayBuffers[this.array.buffer._uuid]=Array.from(new Uint32Array(this.array.buffer))),{uuid:this.uuid,buffer:this.array.buffer._uuid,type:this.array.constructor.name,stride:this.stride}}},tg=new f,hQ=class B{constructor(A,I,g,C=!1){this.isInterleavedBufferAttribute=!0,this.name="",this.data=A,this.itemSize=I,this.offset=g,this.normalized=C}get count(){return this.data.count}get array(){return this.data.array}set needsUpdate(A){this.data.needsUpdate=A}applyMatrix4(A){for(let I=0,g=this.data.count;I<g;I++)tg.fromBufferAttribute(this,I),tg.applyMatrix4(A),this.setXYZ(I,tg.x,tg.y,tg.z);return this}applyNormalMatrix(A){for(let I=0,g=this.count;I<g;I++)tg.fromBufferAttribute(this,I),tg.applyNormalMatrix(A),this.setXYZ(I,tg.x,tg.y,tg.z);return this}transformDirection(A){for(let I=0,g=this.count;I<g;I++)tg.fromBufferAttribute(this,I),tg.transformDirection(A),this.setXYZ(I,tg.x,tg.y,tg.z);return this}getComponent(A,I){let g=this.array[A*this.data.stride+this.offset+I];return this.normalized&&(g=Pg(g,this.array)),g}setComponent(A,I,g){return this.normalized&&(g=DI(g,this.array)),this.data.array[A*this.data.stride+this.offset+I]=g,this}setX(A,I){return this.normalized&&(I=DI(I,this.array)),this.data.array[A*this.data.stride+this.offset]=I,this}setY(A,I){return this.normalized&&(I=DI(I,this.array)),this.data.array[A*this.data.stride+this.offset+1]=I,this}setZ(A,I){return this.normalized&&(I=DI(I,this.array)),this.data.array[A*this.data.stride+this.offset+2]=I,this}setW(A,I){return this.normalized&&(I=DI(I,this.array)),this.data.array[A*this.data.stride+this.offset+3]=I,this}getX(A){let I=this.data.array[A*this.data.stride+this.offset];return this.normalized&&(I=Pg(I,this.array)),I}getY(A){let I=this.data.array[A*this.data.stride+this.offset+1];return this.normalized&&(I=Pg(I,this.array)),I}getZ(A){let I=this.data.array[A*this.data.stride+this.offset+2];return this.normalized&&(I=Pg(I,this.array)),I}getW(A){let I=this.data.array[A*this.data.stride+this.offset+3];return this.normalized&&(I=Pg(I,this.array)),I}setXY(A,I,g){return A=A*this.data.stride+this.offset,this.normalized&&(I=DI(I,this.array),g=DI(g,this.array)),this.data.array[A+0]=I,this.data.array[A+1]=g,this}setXYZ(A,I,g,C){return A=A*this.data.stride+this.offset,this.normalized&&(I=DI(I,this.array),g=DI(g,this.array),C=DI(C,this.array)),this.data.array[A+0]=I,this.data.array[A+1]=g,this.data.array[A+2]=C,this}setXYZW(A,I,g,C,Q){return A=A*this.data.stride+this.offset,this.normalized&&(I=DI(I,this.array),g=DI(g,this.array),C=DI(C,this.array),Q=DI(Q,this.array)),this.data.array[A+0]=I,this.data.array[A+1]=g,this.data.array[A+2]=C,this.data.array[A+3]=Q,this}clone(A){if(A===void 0){console.log("THREE.InterleavedBufferAttribute.clone(): Cloning an interleaved buffer attribute will de-interleave buffer data.");let I=[];for(let g=0;g<this.count;g++){let C=g*this.data.stride+this.offset;for(let Q=0;Q<this.itemSize;Q++)I.push(this.data.array[C+Q])}return new bI(new this.array.constructor(I),this.itemSize,this.normalized)}else return A.interleavedBuffers===void 0&&(A.interleavedBuffers={}),A.interleavedBuffers[this.data.uuid]===void 0&&(A.interleavedBuffers[this.data.uuid]=this.data.clone(A)),new B(A.interleavedBuffers[this.data.uuid],this.itemSize,this.offset,this.normalized)}toJSON(A){if(A===void 0){console.log("THREE.InterleavedBufferAttribute.toJSON(): Serializing an interleaved buffer attribute will de-interleave buffer data.");let I=[];for(let g=0;g<this.count;g++){let C=g*this.data.stride+this.offset;for(let Q=0;Q<this.itemSize;Q++)I.push(this.data.array[C+Q])}return{itemSize:this.itemSize,type:this.array.constructor.name,array:I,normalized:this.normalized}}else return A.interleavedBuffers===void 0&&(A.interleavedBuffers={}),A.interleavedBuffers[this.data.uuid]===void 0&&(A.interleavedBuffers[this.data.uuid]=this.data.toJSON(A)),{isInterleavedBufferAttribute:!0,itemSize:this.itemSize,data:this.data.uuid,offset:this.offset,normalized:this.normalized}}};var yD=new f,GD=new tI,kD=new tI,qc=new f,MD=new YA,Ho=new f,Ks=new Dg,KD=new YA,Us=new yB,Zi=class extends OI{constructor(A,I){super(A,I),this.isSkinnedMesh=!0,this.type="SkinnedMesh",this.bindMode=ds,this.bindMatrix=new YA,this.bindMatrixInverse=new YA,this.boundingBox=null,this.boundingSphere=null}computeBoundingBox(){let A=this.geometry;this.boundingBox===null&&(this.boundingBox=new sg),this.boundingBox.makeEmpty();let I=A.getAttribute("position");for(let g=0;g<I.count;g++)this.getVertexPosition(g,Ho),this.boundingBox.expandByPoint(Ho)}computeBoundingSphere(){let A=this.geometry;this.boundingSphere===null&&(this.boundingSphere=new Dg),this.boundingSphere.makeEmpty();let I=A.getAttribute("position");for(let g=0;g<I.count;g++)this.getVertexPosition(g,Ho),this.boundingSphere.expandByPoint(Ho)}copy(A,I){return super.copy(A,I),this.bindMode=A.bindMode,this.bindMatrix.copy(A.bindMatrix),this.bindMatrixInverse.copy(A.bindMatrixInverse),this.skeleton=A.skeleton,A.boundingBox!==null&&(this.boundingBox=A.boundingBox.clone()),A.boundingSphere!==null&&(this.boundingSphere=A.boundingSphere.clone()),this}raycast(A,I){let g=this.material,C=this.matrixWorld;g!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Ks.copy(this.boundingSphere),Ks.applyMatrix4(C),A.ray.intersectsSphere(Ks)!==!1&&(KD.copy(C).invert(),Us.copy(A.ray).applyMatrix4(KD),!(this.boundingBox!==null&&Us.intersectsBox(this.boundingBox)===!1)&&this._computeIntersections(A,I,Us)))}getVertexPosition(A,I){return super.getVertexPosition(A,I),this.applyBoneTransform(A,I),I}bind(A,I){this.skeleton=A,I===void 0&&(this.updateMatrixWorld(!0),this.skeleton.calculateInverses(),I=this.matrixWorld),this.bindMatrix.copy(I),this.bindMatrixInverse.copy(I).invert()}pose(){this.skeleton.pose()}normalizeSkinWeights(){let A=new tI,I=this.geometry.attributes.skinWeight;for(let g=0,C=I.count;g<C;g++){A.fromBufferAttribute(I,g);let Q=1/A.manhattanLength();Q!==1/0?A.multiplyScalar(Q):A.set(1,0,0,0),I.setXYZW(g,A.x,A.y,A.z,A.w)}}updateMatrixWorld(A){super.updateMatrixWorld(A),this.bindMode===ds?this.bindMatrixInverse.copy(this.matrixWorld).invert():this.bindMode===rr?this.bindMatrixInverse.copy(this.bindMatrix).invert():console.warn("THREE.SkinnedMesh: Unrecognized bindMode: "+this.bindMode)}applyBoneTransform(A,I){let g=this.skeleton,C=this.geometry;GD.fromBufferAttribute(C.attributes.skinIndex,A),kD.fromBufferAttribute(C.attributes.skinWeight,A),yD.copy(I).applyMatrix4(this.bindMatrix),I.set(0,0,0);for(let Q=0;Q<4;Q++){let i=kD.getComponent(Q);if(i!==0){let E=GD.getComponent(Q);MD.multiplyMatrices(g.bones[E].matrixWorld,g.boneInverses[E]),I.addScaledVector(qc.copy(yD).applyMatrix4(MD),i)}}return I.applyMatrix4(this.bindMatrixInverse)}},cQ=class extends FI{constructor(){super(),this.isBone=!0,this.type="Bone"}},vi=class extends ZI{constructor(A=null,I=1,g=1,C,Q,i,E,o,t=gg,e=gg,s,a){super(null,i,E,o,t,e,C,Q,s,a),this.isDataTexture=!0,this.image={data:A,width:I,height:g},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}},UD=new YA,Lc=new YA,Pi=class B{constructor(A=[],I=[]){this.uuid=jg(),this.bones=A.slice(0),this.boneInverses=I,this.boneMatrices=null,this.boneTexture=null,this.init()}init(){let A=this.bones,I=this.boneInverses;if(this.boneMatrices=new Float32Array(A.length*16),I.length===0)this.calculateInverses();else if(A.length!==I.length){console.warn("THREE.Skeleton: Number of inverse bone matrices does not match amount of bones."),this.boneInverses=[];for(let g=0,C=this.bones.length;g<C;g++)this.boneInverses.push(new YA)}}calculateInverses(){this.boneInverses.length=0;for(let A=0,I=this.bones.length;A<I;A++){let g=new YA;this.bones[A]&&g.copy(this.bones[A].matrixWorld).invert(),this.boneInverses.push(g)}}pose(){for(let A=0,I=this.bones.length;A<I;A++){let g=this.bones[A];g&&g.matrixWorld.copy(this.boneInverses[A]).invert()}for(let A=0,I=this.bones.length;A<I;A++){let g=this.bones[A];g&&(g.parent&&g.parent.isBone?(g.matrix.copy(g.parent.matrixWorld).invert(),g.matrix.multiply(g.matrixWorld)):g.matrix.copy(g.matrixWorld),g.matrix.decompose(g.position,g.quaternion,g.scale))}}update(){let A=this.bones,I=this.boneInverses,g=this.boneMatrices,C=this.boneTexture;for(let Q=0,i=A.length;Q<i;Q++){let E=A[Q]?A[Q].matrixWorld:Lc;UD.multiplyMatrices(E,I[Q]),UD.toArray(g,Q*16)}C!==null&&(C.needsUpdate=!0)}clone(){return new B(this.bones,this.boneInverses)}computeBoneTexture(){let A=Math.sqrt(this.bones.length*4);A=Math.ceil(A/4)*4,A=Math.max(A,4);let I=new Float32Array(A*A*4);I.set(this.boneMatrices);let g=new vi(I,A,A,Ng,qg);return g.needsUpdate=!0,this.boneMatrices=I,this.boneTexture=g,this}getBoneByName(A){for(let I=0,g=this.bones.length;I<g;I++){let C=this.bones[I];if(C.name===A)return C}}dispose(){this.boneTexture!==null&&(this.boneTexture.dispose(),this.boneTexture=null)}fromJSON(A,I){this.uuid=A.uuid;for(let g=0,C=A.bones.length;g<C;g++){let Q=A.bones[g],i=I[Q];i===void 0&&(console.warn("THREE.Skeleton: No bone found with UUID:",Q),i=new cQ),this.bones.push(i),this.boneInverses.push(new YA().fromArray(A.boneInverses[g]))}return this.init(),this}toJSON(){let A={metadata:{version:4.7,type:"Skeleton",generator:"Skeleton.toJSON"},bones:[],boneInverses:[]};A.uuid=this.uuid;let I=this.bones,g=this.boneInverses;for(let C=0,Q=I.length;C<Q;C++){let i=I[C];A.bones.push(i.uuid);let E=g[C];A.boneInverses.push(E.toArray())}return A}},VC=class extends bI{constructor(A,I,g,C=1){super(A,I,g),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=C}copy(A){return super.copy(A),this.meshPerAttribute=A.meshPerAttribute,this}toJSON(){let A=super.toJSON();return A.meshPerAttribute=this.meshPerAttribute,A.isInstancedBufferAttribute=!0,A}},QQ=new YA,ND=new YA,To=[],FD=new sg,mc=new YA,pi=new OI,Ri=new Dg,kB=class extends OI{constructor(A,I,g){super(A,I),this.isInstancedMesh=!0,this.instanceMatrix=new VC(new Float32Array(g*16),16),this.instanceColor=null,this.morphTexture=null,this.count=g,this.boundingBox=null,this.boundingSphere=null;for(let C=0;C<g;C++)this.setMatrixAt(C,mc)}computeBoundingBox(){let A=this.geometry,I=this.count;this.boundingBox===null&&(this.boundingBox=new sg),A.boundingBox===null&&A.computeBoundingBox(),this.boundingBox.makeEmpty();for(let g=0;g<I;g++)this.getMatrixAt(g,QQ),FD.copy(A.boundingBox).applyMatrix4(QQ),this.boundingBox.union(FD)}computeBoundingSphere(){let A=this.geometry,I=this.count;this.boundingSphere===null&&(this.boundingSphere=new Dg),A.boundingSphere===null&&A.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let g=0;g<I;g++)this.getMatrixAt(g,QQ),Ri.copy(A.boundingSphere).applyMatrix4(QQ),this.boundingSphere.union(Ri)}copy(A,I){return super.copy(A,I),this.instanceMatrix.copy(A.instanceMatrix),A.morphTexture!==null&&(this.morphTexture=A.morphTexture.clone()),A.instanceColor!==null&&(this.instanceColor=A.instanceColor.clone()),this.count=A.count,A.boundingBox!==null&&(this.boundingBox=A.boundingBox.clone()),A.boundingSphere!==null&&(this.boundingSphere=A.boundingSphere.clone()),this}getColorAt(A,I){I.fromArray(this.instanceColor.array,A*3)}getMatrixAt(A,I){I.fromArray(this.instanceMatrix.array,A*16)}getMorphAt(A,I){let g=I.morphTargetInfluences,C=this.morphTexture.source.data.data,Q=g.length+1,i=A*Q+1;for(let E=0;E<g.length;E++)g[E]=C[i+E]}raycast(A,I){let g=this.matrixWorld,C=this.count;if(pi.geometry=this.geometry,pi.material=this.material,pi.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Ri.copy(this.boundingSphere),Ri.applyMatrix4(g),A.ray.intersectsSphere(Ri)!==!1))for(let Q=0;Q<C;Q++){this.getMatrixAt(Q,QQ),ND.multiplyMatrices(g,QQ),pi.matrixWorld=ND,pi.raycast(A,To);for(let i=0,E=To.length;i<E;i++){let o=To[i];o.instanceId=Q,o.object=this,I.push(o)}To.length=0}}setColorAt(A,I){this.instanceColor===null&&(this.instanceColor=new VC(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),I.toArray(this.instanceColor.array,A*3)}setMatrixAt(A,I){I.toArray(this.instanceMatrix.array,A*16)}setMorphAt(A,I){let g=I.morphTargetInfluences,C=g.length+1;this.morphTexture===null&&(this.morphTexture=new vi(new Float32Array(C*this.count),C,this.count,Nt,qg));let Q=this.morphTexture.source.data.data,i=0;for(let t=0;t<g.length;t++)i+=g[t];let E=this.geometry.morphTargetsRelative?1:1-i,o=C*A;Q[o]=E,Q.set(g,o+1)}updateMorphTargets(){}dispose(){this.dispatchEvent({type:"dispose"}),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null)}},Ns=new f,Hc=new f,Tc=new _A,IC=class{constructor(A=new f(1,0,0),I=0){this.isPlane=!0,this.normal=A,this.constant=I}set(A,I){return this.normal.copy(A),this.constant=I,this}setComponents(A,I,g,C){return this.normal.set(A,I,g),this.constant=C,this}setFromNormalAndCoplanarPoint(A,I){return this.normal.copy(A),this.constant=-I.dot(this.normal),this}setFromCoplanarPoints(A,I,g){let C=Ns.subVectors(g,I).cross(Hc.subVectors(A,I)).normalize();return this.setFromNormalAndCoplanarPoint(C,A),this}copy(A){return this.normal.copy(A.normal),this.constant=A.constant,this}normalize(){let A=1/this.normal.length();return this.normal.multiplyScalar(A),this.constant*=A,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(A){return this.normal.dot(A)+this.constant}distanceToSphere(A){return this.distanceToPoint(A.center)-A.radius}projectPoint(A,I){return I.copy(A).addScaledVector(this.normal,-this.distanceToPoint(A))}intersectLine(A,I){let g=A.delta(Ns),C=this.normal.dot(g);if(C===0)return this.distanceToPoint(A.start)===0?I.copy(A.start):null;let Q=-(A.start.dot(this.normal)+this.constant)/C;return Q<0||Q>1?null:I.copy(A.start).addScaledVector(g,Q)}intersectsLine(A){let I=this.distanceToPoint(A.start),g=this.distanceToPoint(A.end);return I<0&&g>0||g<0&&I>0}intersectsBox(A){return A.intersectsPlane(this)}intersectsSphere(A){return A.intersectsPlane(this)}coplanarPoint(A){return A.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(A,I){let g=I||Tc.getNormalMatrix(A),C=this.coplanarPoint(Ns).applyMatrix4(A),Q=this.normal.applyMatrix3(g).normalize();return this.constant=-C.dot(Q),this}translate(A){return this.constant-=A.dot(this.normal),this}equals(A){return A.normal.equals(this.normal)&&A.constant===this.constant}clone(){return new this.constructor().copy(this)}},aB=new Dg,xc=new WA(.5,.5),xo=new f,wQ=class{constructor(A=new IC,I=new IC,g=new IC,C=new IC,Q=new IC,i=new IC){this.planes=[A,I,g,C,Q,i]}set(A,I,g,C,Q,i){let E=this.planes;return E[0].copy(A),E[1].copy(I),E[2].copy(g),E[3].copy(C),E[4].copy(Q),E[5].copy(i),this}copy(A){let I=this.planes;for(let g=0;g<6;g++)I[g].copy(A.planes[g]);return this}setFromProjectionMatrix(A,I=Wg,g=!1){let C=this.planes,Q=A.elements,i=Q[0],E=Q[1],o=Q[2],t=Q[3],e=Q[4],s=Q[5],a=Q[6],n=Q[7],c=Q[8],w=Q[9],h=Q[10],r=Q[11],k=Q[12],l=Q[13],S=Q[14],U=Q[15];if(C[0].setComponents(t-i,n-e,r-c,U-k).normalize(),C[1].setComponents(t+i,n+e,r+c,U+k).normalize(),C[2].setComponents(t+E,n+s,r+w,U+l).normalize(),C[3].setComponents(t-E,n-s,r-w,U-l).normalize(),g)C[4].setComponents(o,a,h,S).normalize(),C[5].setComponents(t-o,n-a,r-h,U-S).normalize();else if(C[4].setComponents(t-o,n-a,r-h,U-S).normalize(),I===Wg)C[5].setComponents(t+o,n+a,r+h,U+S).normalize();else if(I===mi)C[5].setComponents(o,a,h,S).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+I);return this}intersectsObject(A){if(A.boundingSphere!==void 0)A.boundingSphere===null&&A.computeBoundingSphere(),aB.copy(A.boundingSphere).applyMatrix4(A.matrixWorld);else{let I=A.geometry;I.boundingSphere===null&&I.computeBoundingSphere(),aB.copy(I.boundingSphere).applyMatrix4(A.matrixWorld)}return this.intersectsSphere(aB)}intersectsSprite(A){aB.center.set(0,0,0);let I=xc.distanceTo(A.center);return aB.radius=.7071067811865476+I,aB.applyMatrix4(A.matrixWorld),this.intersectsSphere(aB)}intersectsSphere(A){let I=this.planes,g=A.center,C=-A.radius;for(let Q=0;Q<6;Q++)if(I[Q].distanceToPoint(g)<C)return!1;return!0}intersectsBox(A){let I=this.planes;for(let g=0;g<6;g++){let C=I[g];if(xo.x=C.normal.x>0?A.max.x:A.min.x,xo.y=C.normal.y>0?A.max.y:A.min.y,xo.z=C.normal.z>0?A.max.z:A.min.z,C.distanceToPoint(xo)<0)return!1}return!0}containsPoint(A){let I=this.planes;for(let g=0;g<6;g++)if(I[g].distanceToPoint(A)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}};var SQ=class extends hg{constructor(A){super(),this.isLineBasicMaterial=!0,this.type="LineBasicMaterial",this.color=new fA(16777215),this.map=null,this.linewidth=1,this.linecap="round",this.linejoin="round",this.fog=!0,this.setValues(A)}copy(A){return super.copy(A),this.color.copy(A.color),this.map=A.map,this.linewidth=A.linewidth,this.linecap=A.linecap,this.linejoin=A.linejoin,this.fog=A.fog,this}},gt=new f,Ct=new f,JD=new YA,di=new yB,bo=new Dg,Fs=new f,pD=new f,MB=class extends FI{constructor(A=new vI,I=new SQ){super(),this.isLine=!0,this.type="Line",this.geometry=A,this.material=I,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(A,I){return super.copy(A,I),this.material=Array.isArray(A.material)?A.material.slice():A.material,this.geometry=A.geometry,this}computeLineDistances(){let A=this.geometry;if(A.index===null){let I=A.attributes.position,g=[0];for(let C=1,Q=I.count;C<Q;C++)gt.fromBufferAttribute(I,C-1),Ct.fromBufferAttribute(I,C),g[C]=g[C-1],g[C]+=gt.distanceTo(Ct);A.setAttribute("lineDistance",new yI(g,1))}else console.warn("THREE.Line.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}raycast(A,I){let g=this.geometry,C=this.matrixWorld,Q=A.params.Line.threshold,i=g.drawRange;if(g.boundingSphere===null&&g.computeBoundingSphere(),bo.copy(g.boundingSphere),bo.applyMatrix4(C),bo.radius+=Q,A.ray.intersectsSphere(bo)===!1)return;JD.copy(C).invert(),di.copy(A.ray).applyMatrix4(JD);let E=Q/((this.scale.x+this.scale.y+this.scale.z)/3),o=E*E,t=this.isLineSegments?2:1,e=g.index,a=g.attributes.position;if(e!==null){let n=Math.max(0,i.start),c=Math.min(e.count,i.start+i.count);for(let w=n,h=c-1;w<h;w+=t){let r=e.getX(w),k=e.getX(w+1),l=Oo(this,A,di,o,r,k,w);l&&I.push(l)}if(this.isLineLoop){let w=e.getX(c-1),h=e.getX(n),r=Oo(this,A,di,o,w,h,c-1);r&&I.push(r)}}else{let n=Math.max(0,i.start),c=Math.min(a.count,i.start+i.count);for(let w=n,h=c-1;w<h;w+=t){let r=Oo(this,A,di,o,w,w+1,w);r&&I.push(r)}if(this.isLineLoop){let w=Oo(this,A,di,o,c-1,n,c-1);w&&I.push(w)}}}updateMorphTargets(){let I=this.geometry.morphAttributes,g=Object.keys(I);if(g.length>0){let C=I[g[0]];if(C!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let Q=0,i=C.length;Q<i;Q++){let E=C[Q].name||String(Q);this.morphTargetInfluences.push(0),this.morphTargetDictionary[E]=Q}}}}};function Oo(B,A,I,g,C,Q,i){let E=B.geometry.attributes.position;if(gt.fromBufferAttribute(E,C),Ct.fromBufferAttribute(E,Q),I.distanceSqToSegment(gt,Ct,Fs,pD)>g)return;Fs.applyMatrix4(B.matrixWorld);let t=A.ray.origin.distanceTo(Fs);if(!(t<A.near||t>A.far))return{distance:t,point:pD.clone().applyMatrix4(B.matrixWorld),index:i,face:null,faceIndex:null,barycoord:null,object:B}}var RD=new f,dD=new f,Wi=class extends MB{constructor(A,I){super(A,I),this.isLineSegments=!0,this.type="LineSegments"}computeLineDistances(){let A=this.geometry;if(A.index===null){let I=A.attributes.position,g=[];for(let C=0,Q=I.count;C<Q;C+=2)RD.fromBufferAttribute(I,C),dD.fromBufferAttribute(I,C+1),g[C]=C===0?0:g[C-1],g[C+1]=g[C]+RD.distanceTo(dD);A.setAttribute("lineDistance",new yI(g,1))}else console.warn("THREE.LineSegments.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}},ji=class extends MB{constructor(A,I){super(A,I),this.isLineLoop=!0,this.type="LineLoop"}},lQ=class extends hg{constructor(A){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new fA(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(A)}copy(A){return super.copy(A),this.color.copy(A.color),this.map=A.map,this.alphaMap=A.alphaMap,this.size=A.size,this.sizeAttenuation=A.sizeAttenuation,this.fog=A.fog,this}},uD=new YA,fs=new yB,_o=new Dg,Zo=new f,Vi=class extends FI{constructor(A=new vI,I=new lQ){super(),this.isPoints=!0,this.type="Points",this.geometry=A,this.material=I,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(A,I){return super.copy(A,I),this.material=Array.isArray(A.material)?A.material.slice():A.material,this.geometry=A.geometry,this}raycast(A,I){let g=this.geometry,C=this.matrixWorld,Q=A.params.Points.threshold,i=g.drawRange;if(g.boundingSphere===null&&g.computeBoundingSphere(),_o.copy(g.boundingSphere),_o.applyMatrix4(C),_o.radius+=Q,A.ray.intersectsSphere(_o)===!1)return;uD.copy(C).invert(),fs.copy(A.ray).applyMatrix4(uD);let E=Q/((this.scale.x+this.scale.y+this.scale.z)/3),o=E*E,t=g.index,s=g.attributes.position;if(t!==null){let a=Math.max(0,i.start),n=Math.min(t.count,i.start+i.count);for(let c=a,w=n;c<w;c++){let h=t.getX(c);Zo.fromBufferAttribute(s,h),fD(Zo,h,o,C,A,I,this)}}else{let a=Math.max(0,i.start),n=Math.min(s.count,i.start+i.count);for(let c=a,w=n;c<w;c++)Zo.fromBufferAttribute(s,c),fD(Zo,c,o,C,A,I,this)}}updateMorphTargets(){let I=this.geometry.morphAttributes,g=Object.keys(I);if(g.length>0){let C=I[g[0]];if(C!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let Q=0,i=C.length;Q<i;Q++){let E=C[Q].name||String(Q);this.morphTargetInfluences.push(0),this.morphTargetDictionary[E]=Q}}}}};function fD(B,A,I,g,C,Q,i){let E=fs.distanceSqToPoint(B);if(E<I){let o=new f;fs.closestPointToPoint(B,o),o.applyMatrix4(g);let t=C.ray.origin.distanceTo(o);if(t<C.near||t>C.far)return;Q.push({distance:t,distanceToRay:Math.sqrt(E),point:o,index:A,face:null,faceIndex:null,barycoord:null,object:i})}}var Xi=class extends ZI{constructor(A,I,g,C,Q,i,E,o,t){super(A,I,g,C,Q,i,E,o,t),this.isCanvasTexture=!0,this.needsUpdate=!0}},KB=class extends ZI{constructor(A,I,g=eC,C,Q,i,E=gg,o=gg,t,e=tQ,s=1){if(e!==tQ&&e!==JQ)throw new Error("DepthTexture format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let a={width:A,height:I,depth:s};super(a,C,Q,i,E,o,e,g,t),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(A){return super.copy(A),this.source=new aQ(Object.assign({},A.image)),this.compareFunction=A.compareFunction,this}toJSON(A){let I=super.toJSON(A);return this.compareFunction!==null&&(I.compareFunction=this.compareFunction),I}},zi=class extends ZI{constructor(A=null){super(),this.sourceTexture=A,this.isExternalTexture=!0}copy(A){return super.copy(A),this.sourceTexture=A.sourceTexture,this}};var yQ=class B extends vI{constructor(A=1,I=1,g=1,C=32,Q=1,i=!1,E=0,o=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:A,radiusBottom:I,height:g,radialSegments:C,heightSegments:Q,openEnded:i,thetaStart:E,thetaLength:o};let t=this;C=Math.floor(C),Q=Math.floor(Q);let e=[],s=[],a=[],n=[],c=0,w=[],h=g/2,r=0;k(),i===!1&&(A>0&&l(!0),I>0&&l(!1)),this.setIndex(e),this.setAttribute("position",new yI(s,3)),this.setAttribute("normal",new yI(a,3)),this.setAttribute("uv",new yI(n,2));function k(){let S=new f,U=new f,N=0,p=(I-A)/g;for(let d=0;d<=Q;d++){let M=[],G=d/Q,u=G*(I-A)+A;for(let m=0;m<=C;m++){let O=m/C,v=O*o+E,X=Math.sin(v),j=Math.cos(v);U.x=u*X,U.y=-G*g+h,U.z=u*j,s.push(U.x,U.y,U.z),S.set(X,p,j).normalize(),a.push(S.x,S.y,S.z),n.push(O,1-G),M.push(c++)}w.push(M)}for(let d=0;d<C;d++)for(let M=0;M<Q;M++){let G=w[M][d],u=w[M+1][d],m=w[M+1][d+1],O=w[M][d+1];(A>0||M!==0)&&(e.push(G,u,O),N+=3),(I>0||M!==Q-1)&&(e.push(u,m,O),N+=3)}t.addGroup(r,N,0),r+=N}function l(S){let U=c,N=new WA,p=new f,d=0,M=S===!0?A:I,G=S===!0?1:-1;for(let m=1;m<=C;m++)s.push(0,h*G,0),a.push(0,G,0),n.push(.5,.5),c++;let u=c;for(let m=0;m<=C;m++){let v=m/C*o+E,X=Math.cos(v),j=Math.sin(v);p.x=M*j,p.y=h*G,p.z=M*X,s.push(p.x,p.y,p.z),a.push(0,G,0),N.x=X*.5+.5,N.y=j*.5*G+.5,n.push(N.x,N.y),c++}for(let m=0;m<C;m++){let O=U+m,v=u+m;S===!0?e.push(v,v+1,O):e.push(v+1,v,O),d+=3}t.addGroup(r,d,S===!0?1:2),r+=d}}copy(A){return super.copy(A),this.parameters=Object.assign({},A.parameters),this}static fromJSON(A){return new B(A.radiusTop,A.radiusBottom,A.height,A.radialSegments,A.heightSegments,A.openEnded,A.thetaStart,A.thetaLength)}},GQ=class B extends yQ{constructor(A=1,I=1,g=32,C=1,Q=!1,i=0,E=Math.PI*2){super(0,A,I,g,C,Q,i,E),this.type="ConeGeometry",this.parameters={radius:A,height:I,radialSegments:g,heightSegments:C,openEnded:Q,thetaStart:i,thetaLength:E}}static fromJSON(A){return new B(A.radius,A.height,A.radialSegments,A.heightSegments,A.openEnded,A.thetaStart,A.thetaLength)}},Bt=class B extends vI{constructor(A=[],I=[],g=1,C=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:A,indices:I,radius:g,detail:C};let Q=[],i=[];E(C),t(g),e(),this.setAttribute("position",new yI(Q,3)),this.setAttribute("normal",new yI(Q.slice(),3)),this.setAttribute("uv",new yI(i,2)),C===0?this.computeVertexNormals():this.normalizeNormals();function E(k){let l=new f,S=new f,U=new f;for(let N=0;N<I.length;N+=3)n(I[N+0],l),n(I[N+1],S),n(I[N+2],U),o(l,S,U,k)}function o(k,l,S,U){let N=U+1,p=[];for(let d=0;d<=N;d++){p[d]=[];let M=k.clone().lerp(S,d/N),G=l.clone().lerp(S,d/N),u=N-d;for(let m=0;m<=u;m++)m===0&&d===N?p[d][m]=M:p[d][m]=M.clone().lerp(G,m/u)}for(let d=0;d<N;d++)for(let M=0;M<2*(N-d)-1;M++){let G=Math.floor(M/2);M%2===0?(a(p[d][G+1]),a(p[d+1][G]),a(p[d][G])):(a(p[d][G+1]),a(p[d+1][G+1]),a(p[d+1][G]))}}function t(k){let l=new f;for(let S=0;S<Q.length;S+=3)l.x=Q[S+0],l.y=Q[S+1],l.z=Q[S+2],l.normalize().multiplyScalar(k),Q[S+0]=l.x,Q[S+1]=l.y,Q[S+2]=l.z}function e(){let k=new f;for(let l=0;l<Q.length;l+=3){k.x=Q[l+0],k.y=Q[l+1],k.z=Q[l+2];let S=h(k)/2/Math.PI+.5,U=r(k)/Math.PI+.5;i.push(S,1-U)}c(),s()}function s(){for(let k=0;k<i.length;k+=6){let l=i[k+0],S=i[k+2],U=i[k+4],N=Math.max(l,S,U),p=Math.min(l,S,U);N>.9&&p<.1&&(l<.2&&(i[k+0]+=1),S<.2&&(i[k+2]+=1),U<.2&&(i[k+4]+=1))}}function a(k){Q.push(k.x,k.y,k.z)}function n(k,l){let S=k*3;l.x=A[S+0],l.y=A[S+1],l.z=A[S+2]}function c(){let k=new f,l=new f,S=new f,U=new f,N=new WA,p=new WA,d=new WA;for(let M=0,G=0;M<Q.length;M+=9,G+=6){k.set(Q[M+0],Q[M+1],Q[M+2]),l.set(Q[M+3],Q[M+4],Q[M+5]),S.set(Q[M+6],Q[M+7],Q[M+8]),N.set(i[G+0],i[G+1]),p.set(i[G+2],i[G+3]),d.set(i[G+4],i[G+5]),U.copy(k).add(l).add(S).divideScalar(3);let u=h(U);w(N,G+0,k,u),w(p,G+2,l,u),w(d,G+4,S,u)}}function w(k,l,S,U){U<0&&k.x===1&&(i[l]=k.x-1),S.x===0&&S.z===0&&(i[l]=U/2/Math.PI+.5)}function h(k){return Math.atan2(k.z,-k.x)}function r(k){return Math.atan2(-k.y,Math.sqrt(k.x*k.x+k.z*k.z))}}copy(A){return super.copy(A),this.parameters=Object.assign({},A.parameters),this}static fromJSON(A){return new B(A.vertices,A.indices,A.radius,A.details)}};var $i=class B extends Bt{constructor(A=1,I=0){let g=(1+Math.sqrt(5))/2,C=[-1,g,0,1,g,0,-1,-g,0,1,-g,0,0,-1,g,0,1,g,0,-1,-g,0,1,-g,g,0,-1,g,0,1,-g,0,-1,-g,0,1],Q=[0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1];super(C,Q,A,I),this.type="IcosahedronGeometry",this.parameters={radius:A,detail:I}}static fromJSON(A){return new B(A.radius,A.detail)}};var XC=class B extends vI{constructor(A=1,I=1,g=1,C=1){super(),this.type="PlaneGeometry",this.parameters={width:A,height:I,widthSegments:g,heightSegments:C};let Q=A/2,i=I/2,E=Math.floor(g),o=Math.floor(C),t=E+1,e=o+1,s=A/E,a=I/o,n=[],c=[],w=[],h=[];for(let r=0;r<e;r++){let k=r*a-i;for(let l=0;l<t;l++){let S=l*s-Q;c.push(S,-k,0),w.push(0,0,1),h.push(l/E),h.push(1-r/o)}}for(let r=0;r<o;r++)for(let k=0;k<E;k++){let l=k+t*r,S=k+t*(r+1),U=k+1+t*(r+1),N=k+1+t*r;n.push(l,S,N),n.push(S,U,N)}this.setIndex(n),this.setAttribute("position",new yI(c,3)),this.setAttribute("normal",new yI(w,3)),this.setAttribute("uv",new yI(h,2))}copy(A){return super.copy(A),this.parameters=Object.assign({},A.parameters),this}static fromJSON(A){return new B(A.width,A.height,A.widthSegments,A.heightSegments)}};var AE=class B extends vI{constructor(A=1,I=32,g=16,C=0,Q=Math.PI*2,i=0,E=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:A,widthSegments:I,heightSegments:g,phiStart:C,phiLength:Q,thetaStart:i,thetaLength:E},I=Math.max(3,Math.floor(I)),g=Math.max(2,Math.floor(g));let o=Math.min(i+E,Math.PI),t=0,e=[],s=new f,a=new f,n=[],c=[],w=[],h=[];for(let r=0;r<=g;r++){let k=[],l=r/g,S=0;r===0&&i===0?S=.5/I:r===g&&o===Math.PI&&(S=-.5/I);for(let U=0;U<=I;U++){let N=U/I;s.x=-A*Math.cos(C+N*Q)*Math.sin(i+l*E),s.y=A*Math.cos(i+l*E),s.z=A*Math.sin(C+N*Q)*Math.sin(i+l*E),c.push(s.x,s.y,s.z),a.copy(s).normalize(),w.push(a.x,a.y,a.z),h.push(N+S,1-l),k.push(t++)}e.push(k)}for(let r=0;r<g;r++)for(let k=0;k<I;k++){let l=e[r][k+1],S=e[r][k],U=e[r+1][k],N=e[r+1][k+1];(r!==0||i>0)&&n.push(l,S,N),(r!==g-1||o<Math.PI)&&n.push(S,U,N)}this.setIndex(n),this.setAttribute("position",new yI(c,3)),this.setAttribute("normal",new yI(w,3)),this.setAttribute("uv",new yI(h,2))}copy(A){return super.copy(A),this.parameters=Object.assign({},A.parameters),this}static fromJSON(A){return new B(A.radius,A.widthSegments,A.heightSegments,A.phiStart,A.phiLength,A.thetaStart,A.thetaLength)}};var UB=class B extends vI{constructor(A=1,I=.4,g=12,C=48,Q=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:A,tube:I,radialSegments:g,tubularSegments:C,arc:Q},g=Math.floor(g),C=Math.floor(C);let i=[],E=[],o=[],t=[],e=new f,s=new f,a=new f;for(let n=0;n<=g;n++)for(let c=0;c<=C;c++){let w=c/C*Q,h=n/g*Math.PI*2;s.x=(A+I*Math.cos(h))*Math.cos(w),s.y=(A+I*Math.cos(h))*Math.sin(w),s.z=I*Math.sin(h),E.push(s.x,s.y,s.z),e.x=A*Math.cos(w),e.y=A*Math.sin(w),a.subVectors(s,e).normalize(),o.push(a.x,a.y,a.z),t.push(c/C),t.push(n/g)}for(let n=1;n<=g;n++)for(let c=1;c<=C;c++){let w=(C+1)*n+c-1,h=(C+1)*(n-1)+c-1,r=(C+1)*(n-1)+c,k=(C+1)*n+c;i.push(w,h,k),i.push(h,r,k)}this.setIndex(i),this.setAttribute("position",new yI(E,3)),this.setAttribute("normal",new yI(o,3)),this.setAttribute("uv",new yI(t,2))}copy(A){return super.copy(A),this.parameters=Object.assign({},A.parameters),this}static fromJSON(A){return new B(A.radius,A.tube,A.radialSegments,A.tubularSegments,A.arc)}};var FC=class extends hg{constructor(A){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new fA(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new fA(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=Aa,this.normalScale=new WA(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new rg,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(A)}copy(A){return super.copy(A),this.defines={STANDARD:""},this.color.copy(A.color),this.roughness=A.roughness,this.metalness=A.metalness,this.map=A.map,this.lightMap=A.lightMap,this.lightMapIntensity=A.lightMapIntensity,this.aoMap=A.aoMap,this.aoMapIntensity=A.aoMapIntensity,this.emissive.copy(A.emissive),this.emissiveMap=A.emissiveMap,this.emissiveIntensity=A.emissiveIntensity,this.bumpMap=A.bumpMap,this.bumpScale=A.bumpScale,this.normalMap=A.normalMap,this.normalMapType=A.normalMapType,this.normalScale.copy(A.normalScale),this.displacementMap=A.displacementMap,this.displacementScale=A.displacementScale,this.displacementBias=A.displacementBias,this.roughnessMap=A.roughnessMap,this.metalnessMap=A.metalnessMap,this.alphaMap=A.alphaMap,this.envMap=A.envMap,this.envMapRotation.copy(A.envMapRotation),this.envMapIntensity=A.envMapIntensity,this.wireframe=A.wireframe,this.wireframeLinewidth=A.wireframeLinewidth,this.wireframeLinecap=A.wireframeLinecap,this.wireframeLinejoin=A.wireframeLinejoin,this.flatShading=A.flatShading,this.fog=A.fog,this}},cg=class extends FC{constructor(A){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new WA(1,1),this.clearcoatNormalMap=null,this.ior=1.5,Object.defineProperty(this,"reflectivity",{get:function(){return II(2.5*(this.ior-1)/(this.ior+1),0,1)},set:function(I){this.ior=(1+.4*I)/(1-.4*I)}}),this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessRange=[100,400],this.iridescenceThicknessMap=null,this.sheenColor=new fA(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new fA(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new fA(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._dispersion=0,this._iridescence=0,this._sheen=0,this._transmission=0,this.setValues(A)}get anisotropy(){return this._anisotropy}set anisotropy(A){this._anisotropy>0!=A>0&&this.version++,this._anisotropy=A}get clearcoat(){return this._clearcoat}set clearcoat(A){this._clearcoat>0!=A>0&&this.version++,this._clearcoat=A}get iridescence(){return this._iridescence}set iridescence(A){this._iridescence>0!=A>0&&this.version++,this._iridescence=A}get dispersion(){return this._dispersion}set dispersion(A){this._dispersion>0!=A>0&&this.version++,this._dispersion=A}get sheen(){return this._sheen}set sheen(A){this._sheen>0!=A>0&&this.version++,this._sheen=A}get transmission(){return this._transmission}set transmission(A){this._transmission>0!=A>0&&this.version++,this._transmission=A}copy(A){return super.copy(A),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=A.anisotropy,this.anisotropyRotation=A.anisotropyRotation,this.anisotropyMap=A.anisotropyMap,this.clearcoat=A.clearcoat,this.clearcoatMap=A.clearcoatMap,this.clearcoatRoughness=A.clearcoatRoughness,this.clearcoatRoughnessMap=A.clearcoatRoughnessMap,this.clearcoatNormalMap=A.clearcoatNormalMap,this.clearcoatNormalScale.copy(A.clearcoatNormalScale),this.dispersion=A.dispersion,this.ior=A.ior,this.iridescence=A.iridescence,this.iridescenceMap=A.iridescenceMap,this.iridescenceIOR=A.iridescenceIOR,this.iridescenceThicknessRange=[...A.iridescenceThicknessRange],this.iridescenceThicknessMap=A.iridescenceThicknessMap,this.sheen=A.sheen,this.sheenColor.copy(A.sheenColor),this.sheenColorMap=A.sheenColorMap,this.sheenRoughness=A.sheenRoughness,this.sheenRoughnessMap=A.sheenRoughnessMap,this.transmission=A.transmission,this.transmissionMap=A.transmissionMap,this.thickness=A.thickness,this.thicknessMap=A.thicknessMap,this.attenuationDistance=A.attenuationDistance,this.attenuationColor.copy(A.attenuationColor),this.specularIntensity=A.specularIntensity,this.specularIntensityMap=A.specularIntensityMap,this.specularColor.copy(A.specularColor),this.specularColorMap=A.specularColorMap,this}};var Qt=class extends hg{constructor(A){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=lr,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(A)}copy(A){return super.copy(A),this.depthPacking=A.depthPacking,this.map=A.map,this.alphaMap=A.alphaMap,this.displacementMap=A.displacementMap,this.displacementScale=A.displacementScale,this.displacementBias=A.displacementBias,this.wireframe=A.wireframe,this.wireframeLinewidth=A.wireframeLinewidth,this}},it=class extends hg{constructor(A){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(A)}copy(A){return super.copy(A),this.map=A.map,this.alphaMap=A.alphaMap,this.displacementMap=A.displacementMap,this.displacementScale=A.displacementScale,this.displacementBias=A.displacementBias,this}};function vo(B,A){return!B||B.constructor===A?B:typeof A.BYTES_PER_ELEMENT=="number"?new A(B):Array.prototype.slice.call(B)}function bc(B){return ArrayBuffer.isView(B)&&!(B instanceof DataView)}function Oc(B){function A(C,Q){return B[C]-B[Q]}let I=B.length,g=new Array(I);for(let C=0;C!==I;++C)g[C]=C;return g.sort(A),g}function YD(B,A,I){let g=B.length,C=new B.constructor(g);for(let Q=0,i=0;i!==g;++Q){let E=I[Q]*A;for(let o=0;o!==A;++o)C[i++]=B[E+o]}return C}function fr(B,A,I,g){let C=1,Q=B[0];for(;Q!==void 0&&Q[g]===void 0;)Q=B[C++];if(Q===void 0)return;let i=Q[g];if(i!==void 0)if(Array.isArray(i))do i=Q[g],i!==void 0&&(A.push(Q.time),I.push(...i)),Q=B[C++];while(Q!==void 0);else if(i.toArray!==void 0)do i=Q[g],i!==void 0&&(A.push(Q.time),i.toArray(I,I.length)),Q=B[C++];while(Q!==void 0);else do i=Q[g],i!==void 0&&(A.push(Q.time),I.push(i)),Q=B[C++];while(Q!==void 0)}var JC=class{constructor(A,I,g,C){this.parameterPositions=A,this._cachedIndex=0,this.resultBuffer=C!==void 0?C:new I.constructor(g),this.sampleValues=I,this.valueSize=g,this.settings=null,this.DefaultSettings_={}}evaluate(A){let I=this.parameterPositions,g=this._cachedIndex,C=I[g],Q=I[g-1];A:{I:{let i;g:{C:if(!(A<C)){for(let E=g+2;;){if(C===void 0){if(A<Q)break C;return g=I.length,this._cachedIndex=g,this.copySampleValue_(g-1)}if(g===E)break;if(Q=C,C=I[++g],A<C)break I}i=I.length;break g}if(!(A>=Q)){let E=I[1];A<E&&(g=2,Q=E);for(let o=g-2;;){if(Q===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(g===o)break;if(C=Q,Q=I[--g-1],A>=Q)break I}i=g,g=0;break g}break A}for(;g<i;){let E=g+i>>>1;A<I[E]?i=E:g=E+1}if(C=I[g],Q=I[g-1],Q===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(C===void 0)return g=I.length,this._cachedIndex=g,this.copySampleValue_(g-1)}this._cachedIndex=g,this.intervalChanged_(g,Q,C)}return this.interpolate_(g,Q,A,C)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(A){let I=this.resultBuffer,g=this.sampleValues,C=this.valueSize,Q=A*C;for(let i=0;i!==C;++i)I[i]=g[Q+i];return I}interpolate_(){throw new Error("call to abstract method")}intervalChanged_(){}},Et=class extends JC{constructor(A,I,g,C){super(A,I,g,C),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:DB,endingEnd:DB}}intervalChanged_(A,I,g){let C=this.parameterPositions,Q=A-2,i=A+1,E=C[Q],o=C[i];if(E===void 0)switch(this.getSettings_().endingStart){case rB:Q=A,E=2*I-g;break;case qi:Q=C.length-2,E=I+C[Q]-C[Q+1];break;default:Q=A,E=g}if(o===void 0)switch(this.getSettings_().endingEnd){case rB:i=A,o=2*g-I;break;case qi:i=1,o=g+C[1]-C[0];break;default:i=A-1,o=I}let t=(g-I)*.5,e=this.valueSize;this._weightPrev=t/(I-E),this._weightNext=t/(o-g),this._offsetPrev=Q*e,this._offsetNext=i*e}interpolate_(A,I,g,C){let Q=this.resultBuffer,i=this.sampleValues,E=this.valueSize,o=A*E,t=o-E,e=this._offsetPrev,s=this._offsetNext,a=this._weightPrev,n=this._weightNext,c=(g-I)/(C-I),w=c*c,h=w*c,r=-a*h+2*a*w-a*c,k=(1+a)*h+(-1.5-2*a)*w+(-.5+a)*c+1,l=(-1-n)*h+(1.5+n)*w+.5*c,S=n*h-n*w;for(let U=0;U!==E;++U)Q[U]=r*i[e+U]+k*i[t+U]+l*i[o+U]+S*i[s+U];return Q}},IE=class extends JC{constructor(A,I,g,C){super(A,I,g,C)}interpolate_(A,I,g,C){let Q=this.resultBuffer,i=this.sampleValues,E=this.valueSize,o=A*E,t=o-E,e=(g-I)/(C-I),s=1-e;for(let a=0;a!==E;++a)Q[a]=i[t+a]*s+i[o+a]*e;return Q}},ot=class extends JC{constructor(A,I,g,C){super(A,I,g,C)}interpolate_(A){return this.copySampleValue_(A-1)}},wg=class{constructor(A,I,g,C){if(A===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(I===void 0||I.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+A);this.name=A,this.times=vo(I,this.TimeBufferType),this.values=vo(g,this.ValueBufferType),this.setInterpolation(C||this.DefaultInterpolation)}static toJSON(A){let I=A.constructor,g;if(I.toJSON!==this.toJSON)g=I.toJSON(A);else{g={name:A.name,times:vo(A.times,Array),values:vo(A.values,Array)};let C=A.getInterpolation();C!==A.DefaultInterpolation&&(g.interpolation=C)}return g.type=A.ValueTypeName,g}InterpolantFactoryMethodDiscrete(A){return new ot(this.times,this.values,this.getValueSize(),A)}InterpolantFactoryMethodLinear(A){return new IE(this.times,this.values,this.getValueSize(),A)}InterpolantFactoryMethodSmooth(A){return new Et(this.times,this.values,this.getValueSize(),A)}setInterpolation(A){let I;switch(A){case wB:I=this.InterpolantFactoryMethodDiscrete;break;case SB:I=this.InterpolantFactoryMethodLinear;break;case Po:I=this.InterpolantFactoryMethodSmooth;break}if(I===void 0){let g="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(A!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(g);return console.warn("THREE.KeyframeTrack:",g),this}return this.createInterpolant=I,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return wB;case this.InterpolantFactoryMethodLinear:return SB;case this.InterpolantFactoryMethodSmooth:return Po}}getValueSize(){return this.values.length/this.times.length}shift(A){if(A!==0){let I=this.times;for(let g=0,C=I.length;g!==C;++g)I[g]+=A}return this}scale(A){if(A!==1){let I=this.times;for(let g=0,C=I.length;g!==C;++g)I[g]*=A}return this}trim(A,I){let g=this.times,C=g.length,Q=0,i=C-1;for(;Q!==C&&g[Q]<A;)++Q;for(;i!==-1&&g[i]>I;)--i;if(++i,Q!==0||i!==C){Q>=i&&(i=Math.max(i,1),Q=i-1);let E=this.getValueSize();this.times=g.slice(Q,i),this.values=this.values.slice(Q*E,i*E)}return this}validate(){let A=!0,I=this.getValueSize();I-Math.floor(I)!==0&&(console.error("THREE.KeyframeTrack: Invalid value size in track.",this),A=!1);let g=this.times,C=this.values,Q=g.length;Q===0&&(console.error("THREE.KeyframeTrack: Track is empty.",this),A=!1);let i=null;for(let E=0;E!==Q;E++){let o=g[E];if(typeof o=="number"&&isNaN(o)){console.error("THREE.KeyframeTrack: Time is not a valid number.",this,E,o),A=!1;break}if(i!==null&&i>o){console.error("THREE.KeyframeTrack: Out of order keys.",this,E,o,i),A=!1;break}i=o}if(C!==void 0&&bc(C))for(let E=0,o=C.length;E!==o;++E){let t=C[E];if(isNaN(t)){console.error("THREE.KeyframeTrack: Value is not a valid number.",this,E,t),A=!1;break}}return A}optimize(){let A=this.times.slice(),I=this.values.slice(),g=this.getValueSize(),C=this.getInterpolation()===Po,Q=A.length-1,i=1;for(let E=1;E<Q;++E){let o=!1,t=A[E],e=A[E+1];if(t!==e&&(E!==1||t!==A[0]))if(C)o=!0;else{let s=E*g,a=s-g,n=s+g;for(let c=0;c!==g;++c){let w=I[s+c];if(w!==I[a+c]||w!==I[n+c]){o=!0;break}}}if(o){if(E!==i){A[i]=A[E];let s=E*g,a=i*g;for(let n=0;n!==g;++n)I[a+n]=I[s+n]}++i}}if(Q>0){A[i]=A[Q];for(let E=Q*g,o=i*g,t=0;t!==g;++t)I[o+t]=I[E+t];++i}return i!==A.length?(this.times=A.slice(0,i),this.values=I.slice(0,i*g)):(this.times=A,this.values=I),this}clone(){let A=this.times.slice(),I=this.values.slice(),g=this.constructor,C=new g(this.name,A,I);return C.createInterpolant=this.createInterpolant,C}};wg.prototype.ValueTypeName="";wg.prototype.TimeBufferType=Float32Array;wg.prototype.ValueBufferType=Float32Array;wg.prototype.DefaultInterpolation=SB;var pC=class extends wg{constructor(A,I,g){super(A,I,g)}};pC.prototype.ValueTypeName="bool";pC.prototype.ValueBufferType=Array;pC.prototype.DefaultInterpolation=wB;pC.prototype.InterpolantFactoryMethodLinear=void 0;pC.prototype.InterpolantFactoryMethodSmooth=void 0;var gE=class extends wg{constructor(A,I,g,C){super(A,I,g,C)}};gE.prototype.ValueTypeName="color";var QC=class extends wg{constructor(A,I,g,C){super(A,I,g,C)}};QC.prototype.ValueTypeName="number";var tt=class extends JC{constructor(A,I,g,C){super(A,I,g,C)}interpolate_(A,I,g,C){let Q=this.resultBuffer,i=this.sampleValues,E=this.valueSize,o=(g-I)/(C-I),t=A*E;for(let e=t+E;t!==e;t+=4)MI.slerpFlat(Q,0,i,t-E,i,t,o);return Q}},iC=class extends wg{constructor(A,I,g,C){super(A,I,g,C)}InterpolantFactoryMethodLinear(A){return new tt(this.times,this.values,this.getValueSize(),A)}};iC.prototype.ValueTypeName="quaternion";iC.prototype.InterpolantFactoryMethodSmooth=void 0;var RC=class extends wg{constructor(A,I,g){super(A,I,g)}};RC.prototype.ValueTypeName="string";RC.prototype.ValueBufferType=Array;RC.prototype.DefaultInterpolation=wB;RC.prototype.InterpolantFactoryMethodLinear=void 0;RC.prototype.InterpolantFactoryMethodSmooth=void 0;var EC=class extends wg{constructor(A,I,g,C){super(A,I,g,C)}};EC.prototype.ValueTypeName="vector";var dC=class{constructor(A="",I=-1,g=[],C=Qe){this.name=A,this.tracks=g,this.duration=I,this.blendMode=C,this.uuid=jg(),this.userData={},this.duration<0&&this.resetDuration()}static parse(A){let I=[],g=A.tracks,C=1/(A.fps||1);for(let i=0,E=g.length;i!==E;++i)I.push(Zc(g[i]).scale(C));let Q=new this(A.name,A.duration,I,A.blendMode);return Q.uuid=A.uuid,Q.userData=JSON.parse(A.userData||"{}"),Q}static toJSON(A){let I=[],g=A.tracks,C={name:A.name,duration:A.duration,tracks:I,uuid:A.uuid,blendMode:A.blendMode,userData:JSON.stringify(A.userData)};for(let Q=0,i=g.length;Q!==i;++Q)I.push(wg.toJSON(g[Q]));return C}static CreateFromMorphTargetSequence(A,I,g,C){let Q=I.length,i=[];for(let E=0;E<Q;E++){let o=[],t=[];o.push((E+Q-1)%Q,E,(E+1)%Q),t.push(0,1,0);let e=Oc(o);o=YD(o,1,e),t=YD(t,1,e),!C&&o[0]===0&&(o.push(Q),t.push(t[0])),i.push(new QC(".morphTargetInfluences["+I[E].name+"]",o,t).scale(1/g))}return new this(A,-1,i)}static findByName(A,I){let g=A;if(!Array.isArray(A)){let C=A;g=C.geometry&&C.geometry.animations||C.animations}for(let C=0;C<g.length;C++)if(g[C].name===I)return g[C];return null}static CreateClipsFromMorphTargetSequences(A,I,g){let C={},Q=/^([\w-]*?)([\d]+)$/;for(let E=0,o=A.length;E<o;E++){let t=A[E],e=t.name.match(Q);if(e&&e.length>1){let s=e[1],a=C[s];a||(C[s]=a=[]),a.push(t)}}let i=[];for(let E in C)i.push(this.CreateFromMorphTargetSequence(E,C[E],I,g));return i}static parseAnimation(A,I){if(console.warn("THREE.AnimationClip: parseAnimation() is deprecated and will be removed with r185"),!A)return console.error("THREE.AnimationClip: No animation in JSONLoader data."),null;let g=function(s,a,n,c,w){if(n.length!==0){let h=[],r=[];fr(n,h,r,c),h.length!==0&&w.push(new s(a,h,r))}},C=[],Q=A.name||"default",i=A.fps||30,E=A.blendMode,o=A.length||-1,t=A.hierarchy||[];for(let s=0;s<t.length;s++){let a=t[s].keys;if(!(!a||a.length===0))if(a[0].morphTargets){let n={},c;for(c=0;c<a.length;c++)if(a[c].morphTargets)for(let w=0;w<a[c].morphTargets.length;w++)n[a[c].morphTargets[w]]=-1;for(let w in n){let h=[],r=[];for(let k=0;k!==a[c].morphTargets.length;++k){let l=a[c];h.push(l.time),r.push(l.morphTarget===w?1:0)}C.push(new QC(".morphTargetInfluence["+w+"]",h,r))}o=n.length*i}else{let n=".bones["+I[s].name+"]";g(EC,n+".position",a,"pos",C),g(iC,n+".quaternion",a,"rot",C),g(EC,n+".scale",a,"scl",C)}}return C.length===0?null:new this(Q,o,C,E)}resetDuration(){let A=this.tracks,I=0;for(let g=0,C=A.length;g!==C;++g){let Q=this.tracks[g];I=Math.max(I,Q.times[Q.times.length-1])}return this.duration=I,this}trim(){for(let A=0;A<this.tracks.length;A++)this.tracks[A].trim(0,this.duration);return this}validate(){let A=!0;for(let I=0;I<this.tracks.length;I++)A=A&&this.tracks[I].validate();return A}optimize(){for(let A=0;A<this.tracks.length;A++)this.tracks[A].optimize();return this}clone(){let A=[];for(let g=0;g<this.tracks.length;g++)A.push(this.tracks[g].clone());let I=new this.constructor(this.name,this.duration,A,this.blendMode);return I.userData=JSON.parse(JSON.stringify(this.userData)),I}toJSON(){return this.constructor.toJSON(this)}};function _c(B){switch(B.toLowerCase()){case"scalar":case"double":case"float":case"number":case"integer":return QC;case"vector":case"vector2":case"vector3":case"vector4":return EC;case"color":return gE;case"quaternion":return iC;case"bool":case"boolean":return pC;case"string":return RC}throw new Error("THREE.KeyframeTrack: Unsupported typeName: "+B)}function Zc(B){if(B.type===void 0)throw new Error("THREE.KeyframeTrack: track type undefined, can not parse");let A=_c(B.type);if(B.times===void 0){let I=[],g=[];fr(B.keys,I,g,"value"),B.times=I,B.values=g}return A.parse!==void 0?A.parse(B):new A(B.name,B.times,B.values,B.interpolation)}var CC={enabled:!1,files:{},add:function(B,A){this.enabled!==!1&&(this.files[B]=A)},get:function(B){if(this.enabled!==!1)return this.files[B]},remove:function(B){delete this.files[B]},clear:function(){this.files={}}},et=class{constructor(A,I,g){let C=this,Q=!1,i=0,E=0,o,t=[];this.onStart=void 0,this.onLoad=A,this.onProgress=I,this.onError=g,this.abortController=new AbortController,this.itemStart=function(e){E++,Q===!1&&C.onStart!==void 0&&C.onStart(e,i,E),Q=!0},this.itemEnd=function(e){i++,C.onProgress!==void 0&&C.onProgress(e,i,E),i===E&&(Q=!1,C.onLoad!==void 0&&C.onLoad())},this.itemError=function(e){C.onError!==void 0&&C.onError(e)},this.resolveURL=function(e){return o?o(e):e},this.setURLModifier=function(e){return o=e,this},this.addHandler=function(e,s){return t.push(e,s),this},this.removeHandler=function(e){let s=t.indexOf(e);return s!==-1&&t.splice(s,2),this},this.getHandler=function(e){for(let s=0,a=t.length;s<a;s+=2){let n=t[s],c=t[s+1];if(n.global&&(n.lastIndex=0),n.test(e))return c}return null},this.abort=function(){return this.abortController.abort(),this.abortController=new AbortController,this}}},Yr=new et,oC=class{constructor(A){this.manager=A!==void 0?A:Yr,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={}}load(){}loadAsync(A,I){let g=this;return new Promise(function(C,Q){g.load(A,C,I,Q)})}parse(){}setCrossOrigin(A){return this.crossOrigin=A,this}setWithCredentials(A){return this.withCredentials=A,this}setPath(A){return this.path=A,this}setResourcePath(A){return this.resourcePath=A,this}setRequestHeader(A){return this.requestHeader=A,this}abort(){return this}};oC.DEFAULT_MATERIAL_NAME="__DEFAULT";var UC={},Ys=class extends Error{constructor(A,I){super(A),this.response=I}},kQ=class extends oC{constructor(A){super(A),this.mimeType="",this.responseType="",this._abortController=new AbortController}load(A,I,g,C){A===void 0&&(A=""),this.path!==void 0&&(A=this.path+A),A=this.manager.resolveURL(A);let Q=CC.get(`file:${A}`);if(Q!==void 0)return this.manager.itemStart(A),setTimeout(()=>{I&&I(Q),this.manager.itemEnd(A)},0),Q;if(UC[A]!==void 0){UC[A].push({onLoad:I,onProgress:g,onError:C});return}UC[A]=[],UC[A].push({onLoad:I,onProgress:g,onError:C});let i=new Request(A,{headers:new Headers(this.requestHeader),credentials:this.withCredentials?"include":"same-origin",signal:typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal}),E=this.mimeType,o=this.responseType;fetch(i).then(t=>{if(t.status===200||t.status===0){if(t.status===0&&console.warn("THREE.FileLoader: HTTP Status 0 received."),typeof ReadableStream>"u"||t.body===void 0||t.body.getReader===void 0)return t;let e=UC[A],s=t.body.getReader(),a=t.headers.get("X-File-Size")||t.headers.get("Content-Length"),n=a?parseInt(a):0,c=n!==0,w=0,h=new ReadableStream({start(r){k();function k(){s.read().then(({done:l,value:S})=>{if(l)r.close();else{w+=S.byteLength;let U=new ProgressEvent("progress",{lengthComputable:c,loaded:w,total:n});for(let N=0,p=e.length;N<p;N++){let d=e[N];d.onProgress&&d.onProgress(U)}r.enqueue(S),k()}},l=>{r.error(l)})}}});return new Response(h)}else throw new Ys(`fetch for "${t.url}" responded with ${t.status}: ${t.statusText}`,t)}).then(t=>{switch(o){case"arraybuffer":return t.arrayBuffer();case"blob":return t.blob();case"document":return t.text().then(e=>new DOMParser().parseFromString(e,E));case"json":return t.json();default:if(E==="")return t.text();{let s=/charset="?([^;"\s]*)"?/i.exec(E),a=s&&s[1]?s[1].toLowerCase():void 0,n=new TextDecoder(a);return t.arrayBuffer().then(c=>n.decode(c))}}}).then(t=>{CC.add(`file:${A}`,t);let e=UC[A];delete UC[A];for(let s=0,a=e.length;s<a;s++){let n=e[s];n.onLoad&&n.onLoad(t)}}).catch(t=>{let e=UC[A];if(e===void 0)throw this.manager.itemError(A),t;delete UC[A];for(let s=0,a=e.length;s<a;s++){let n=e[s];n.onError&&n.onError(t)}this.manager.itemError(A)}).finally(()=>{this.manager.itemEnd(A)}),this.manager.itemStart(A)}setResponseType(A){return this.responseType=A,this}setMimeType(A){return this.mimeType=A,this}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var iQ=new WeakMap,st=class extends oC{constructor(A){super(A)}load(A,I,g,C){this.path!==void 0&&(A=this.path+A),A=this.manager.resolveURL(A);let Q=this,i=CC.get(`image:${A}`);if(i!==void 0){if(i.complete===!0)Q.manager.itemStart(A),setTimeout(function(){I&&I(i),Q.manager.itemEnd(A)},0);else{let s=iQ.get(i);s===void 0&&(s=[],iQ.set(i,s)),s.push({onLoad:I,onError:C})}return i}let E=eQ("img");function o(){e(),I&&I(this);let s=iQ.get(this)||[];for(let a=0;a<s.length;a++){let n=s[a];n.onLoad&&n.onLoad(this)}iQ.delete(this),Q.manager.itemEnd(A)}function t(s){e(),C&&C(s),CC.remove(`image:${A}`);let a=iQ.get(this)||[];for(let n=0;n<a.length;n++){let c=a[n];c.onError&&c.onError(s)}iQ.delete(this),Q.manager.itemError(A),Q.manager.itemEnd(A)}function e(){E.removeEventListener("load",o,!1),E.removeEventListener("error",t,!1)}return E.addEventListener("load",o,!1),E.addEventListener("error",t,!1),A.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(E.crossOrigin=this.crossOrigin),CC.add(`image:${A}`,E),Q.manager.itemStart(A),E.src=A,E}};var CE=class extends oC{constructor(A){super(A)}load(A,I,g,C){let Q=new ZI,i=new st(this.manager);return i.setCrossOrigin(this.crossOrigin),i.setPath(this.path),i.load(A,function(E){Q.image=E,Q.needsUpdate=!0,I!==void 0&&I(Q)},g,C),Q}},NB=class extends FI{constructor(A,I=1){super(),this.isLight=!0,this.type="Light",this.color=new fA(A),this.intensity=I}dispose(){}copy(A,I){return super.copy(A,I),this.color.copy(A.color),this.intensity=A.intensity,this}toJSON(A){let I=super.toJSON(A);return I.object.color=this.color.getHex(),I.object.intensity=this.intensity,this.groundColor!==void 0&&(I.object.groundColor=this.groundColor.getHex()),this.distance!==void 0&&(I.object.distance=this.distance),this.angle!==void 0&&(I.object.angle=this.angle),this.decay!==void 0&&(I.object.decay=this.decay),this.penumbra!==void 0&&(I.object.penumbra=this.penumbra),this.shadow!==void 0&&(I.object.shadow=this.shadow.toJSON()),this.target!==void 0&&(I.object.target=this.target.uuid),I}},BE=class extends NB{constructor(A,I,g){super(A,g),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(FI.DEFAULT_UP),this.updateMatrix(),this.groundColor=new fA(I)}copy(A,I){return super.copy(A,I),this.groundColor.copy(A.groundColor),this}},Js=new YA,qD=new f,LD=new f,QE=class{constructor(A){this.camera=A,this.intensity=1,this.bias=0,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new WA(512,512),this.mapType=zg,this.map=null,this.mapPass=null,this.matrix=new YA,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new wQ,this._frameExtents=new WA(1,1),this._viewportCount=1,this._viewports=[new tI(0,0,1,1)]}getViewportCount(){return this._viewportCount}getFrustum(){return this._frustum}updateMatrices(A){let I=this.camera,g=this.matrix;qD.setFromMatrixPosition(A.matrixWorld),I.position.copy(qD),LD.setFromMatrixPosition(A.target.matrixWorld),I.lookAt(LD),I.updateMatrixWorld(),Js.multiplyMatrices(I.projectionMatrix,I.matrixWorldInverse),this._frustum.setFromProjectionMatrix(Js,I.coordinateSystem,I.reversedDepth),I.reversedDepth?g.set(.5,0,0,.5,0,.5,0,.5,0,0,1,0,0,0,0,1):g.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1),g.multiply(Js)}getViewport(A){return this._viewports[A]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(A){return this.camera=A.camera.clone(),this.intensity=A.intensity,this.bias=A.bias,this.radius=A.radius,this.autoUpdate=A.autoUpdate,this.needsUpdate=A.needsUpdate,this.normalBias=A.normalBias,this.blurSamples=A.blurSamples,this.mapSize.copy(A.mapSize),this}clone(){return new this.constructor().copy(this)}toJSON(){let A={};return this.intensity!==1&&(A.intensity=this.intensity),this.bias!==0&&(A.bias=this.bias),this.normalBias!==0&&(A.normalBias=this.normalBias),this.radius!==1&&(A.radius=this.radius),(this.mapSize.x!==512||this.mapSize.y!==512)&&(A.mapSize=this.mapSize.toArray()),A.camera=this.camera.toJSON(!1).object,delete A.camera.matrix,A}},qs=class extends QE{constructor(){super(new $I(50,1,.5,500)),this.isSpotLightShadow=!0,this.focus=1,this.aspect=1}updateMatrices(A){let I=this.camera,g=lB*2*A.angle*this.focus,C=this.mapSize.width/this.mapSize.height*this.aspect,Q=A.distance||I.far;(g!==I.fov||C!==I.aspect||Q!==I.far)&&(I.fov=g,I.aspect=C,I.far=Q,I.updateProjectionMatrix()),super.updateMatrices(A)}copy(A){return super.copy(A),this.focus=A.focus,this}},iE=class extends NB{constructor(A,I,g=0,C=Math.PI/3,Q=0,i=2){super(A,I),this.isSpotLight=!0,this.type="SpotLight",this.position.copy(FI.DEFAULT_UP),this.updateMatrix(),this.target=new FI,this.distance=g,this.angle=C,this.penumbra=Q,this.decay=i,this.map=null,this.shadow=new qs}get power(){return this.intensity*Math.PI}set power(A){this.intensity=A/Math.PI}dispose(){this.shadow.dispose()}copy(A,I){return super.copy(A,I),this.distance=A.distance,this.angle=A.angle,this.penumbra=A.penumbra,this.decay=A.decay,this.target=A.target.clone(),this.shadow=A.shadow.clone(),this}},mD=new YA,ui=new f,ps=new f,Ls=class extends QE{constructor(){super(new $I(90,1,.5,500)),this.isPointLightShadow=!0,this._frameExtents=new WA(4,2),this._viewportCount=6,this._viewports=[new tI(2,1,1,1),new tI(0,1,1,1),new tI(3,1,1,1),new tI(1,1,1,1),new tI(3,0,1,1),new tI(1,0,1,1)],this._cubeDirections=[new f(1,0,0),new f(-1,0,0),new f(0,0,1),new f(0,0,-1),new f(0,1,0),new f(0,-1,0)],this._cubeUps=[new f(0,1,0),new f(0,1,0),new f(0,1,0),new f(0,1,0),new f(0,0,1),new f(0,0,-1)]}updateMatrices(A,I=0){let g=this.camera,C=this.matrix,Q=A.distance||g.far;Q!==g.far&&(g.far=Q,g.updateProjectionMatrix()),ui.setFromMatrixPosition(A.matrixWorld),g.position.copy(ui),ps.copy(g.position),ps.add(this._cubeDirections[I]),g.up.copy(this._cubeUps[I]),g.lookAt(ps),g.updateMatrixWorld(),C.makeTranslation(-ui.x,-ui.y,-ui.z),mD.multiplyMatrices(g.projectionMatrix,g.matrixWorldInverse),this._frustum.setFromProjectionMatrix(mD,g.coordinateSystem,g.reversedDepth)}},EE=class extends NB{constructor(A,I,g=0,C=2){super(A,I),this.isPointLight=!0,this.type="PointLight",this.distance=g,this.decay=C,this.shadow=new Ls}get power(){return this.intensity*4*Math.PI}set power(A){this.intensity=A/(4*Math.PI)}dispose(){this.shadow.dispose()}copy(A,I){return super.copy(A,I),this.distance=A.distance,this.decay=A.decay,this.shadow=A.shadow.clone(),this}},uC=class extends GB{constructor(A=-1,I=1,g=1,C=-1,Q=.1,i=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=A,this.right=I,this.top=g,this.bottom=C,this.near=Q,this.far=i,this.updateProjectionMatrix()}copy(A,I){return super.copy(A,I),this.left=A.left,this.right=A.right,this.top=A.top,this.bottom=A.bottom,this.near=A.near,this.far=A.far,this.zoom=A.zoom,this.view=A.view===null?null:Object.assign({},A.view),this}setViewOffset(A,I,g,C,Q,i){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=A,this.view.fullHeight=I,this.view.offsetX=g,this.view.offsetY=C,this.view.width=Q,this.view.height=i,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let A=(this.right-this.left)/(2*this.zoom),I=(this.top-this.bottom)/(2*this.zoom),g=(this.right+this.left)/2,C=(this.top+this.bottom)/2,Q=g-A,i=g+A,E=C+I,o=C-I;if(this.view!==null&&this.view.enabled){let t=(this.right-this.left)/this.view.fullWidth/this.zoom,e=(this.top-this.bottom)/this.view.fullHeight/this.zoom;Q+=t*this.view.offsetX,i=Q+t*this.view.width,E-=e*this.view.offsetY,o=E-e*this.view.height}this.projectionMatrix.makeOrthographic(Q,i,E,o,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(A){let I=super.toJSON(A);return I.object.zoom=this.zoom,I.object.left=this.left,I.object.right=this.right,I.object.top=this.top,I.object.bottom=this.bottom,I.object.near=this.near,I.object.far=this.far,this.view!==null&&(I.object.view=Object.assign({},this.view)),I}},ms=class extends QE{constructor(){super(new uC(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},zC=class extends NB{constructor(A,I){super(A,I),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(FI.DEFAULT_UP),this.updateMatrix(),this.target=new FI,this.shadow=new ms}dispose(){this.shadow.dispose()}copy(A){return super.copy(A),this.target=A.target.clone(),this.shadow=A.shadow.clone(),this}};var fC=class{static extractUrlBase(A){let I=A.lastIndexOf("/");return I===-1?"./":A.slice(0,I+1)}static resolveURL(A,I){return typeof A!="string"||A===""?"":(/^https?:\/\//i.test(I)&&/^\//.test(A)&&(I=I.replace(/(^https?:\/\/[^\/]+).*/i,"$1")),/^(https?:)?\/\//i.test(A)||/^data:.*,.*$/i.test(A)||/^blob:.*$/i.test(A)?A:I+A)}};var Rs=new WeakMap,oE=class extends oC{constructor(A){super(A),this.isImageBitmapLoader=!0,typeof createImageBitmap>"u"&&console.warn("THREE.ImageBitmapLoader: createImageBitmap() not supported."),typeof fetch>"u"&&console.warn("THREE.ImageBitmapLoader: fetch() not supported."),this.options={premultiplyAlpha:"none"},this._abortController=new AbortController}setOptions(A){return this.options=A,this}load(A,I,g,C){A===void 0&&(A=""),this.path!==void 0&&(A=this.path+A),A=this.manager.resolveURL(A);let Q=this,i=CC.get(`image-bitmap:${A}`);if(i!==void 0){if(Q.manager.itemStart(A),i.then){i.then(t=>{if(Rs.has(i)===!0)C&&C(Rs.get(i)),Q.manager.itemError(A),Q.manager.itemEnd(A);else return I&&I(t),Q.manager.itemEnd(A),t});return}return setTimeout(function(){I&&I(i),Q.manager.itemEnd(A)},0),i}let E={};E.credentials=this.crossOrigin==="anonymous"?"same-origin":"include",E.headers=this.requestHeader,E.signal=typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal;let o=fetch(A,E).then(function(t){return t.blob()}).then(function(t){return createImageBitmap(t,Object.assign(Q.options,{colorSpaceConversion:"none"}))}).then(function(t){return CC.add(`image-bitmap:${A}`,t),I&&I(t),Q.manager.itemEnd(A),t}).catch(function(t){C&&C(t),Rs.set(o,t),CC.remove(`image-bitmap:${A}`),Q.manager.itemError(A),Q.manager.itemEnd(A)});CC.add(`image-bitmap:${A}`,o),Q.manager.itemStart(A)}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var at=class extends $I{constructor(A=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=A}};var nt=class{constructor(A,I,g){this.binding=A,this.valueSize=g;let C,Q,i;switch(I){case"quaternion":C=this._slerp,Q=this._slerpAdditive,i=this._setAdditiveIdentityQuaternion,this.buffer=new Float64Array(g*6),this._workIndex=5;break;case"string":case"bool":C=this._select,Q=this._select,i=this._setAdditiveIdentityOther,this.buffer=new Array(g*5);break;default:C=this._lerp,Q=this._lerpAdditive,i=this._setAdditiveIdentityNumeric,this.buffer=new Float64Array(g*5)}this._mixBufferRegion=C,this._mixBufferRegionAdditive=Q,this._setIdentity=i,this._origIndex=3,this._addIndex=4,this.cumulativeWeight=0,this.cumulativeWeightAdditive=0,this.useCount=0,this.referenceCount=0}accumulate(A,I){let g=this.buffer,C=this.valueSize,Q=A*C+C,i=this.cumulativeWeight;if(i===0){for(let E=0;E!==C;++E)g[Q+E]=g[E];i=I}else{i+=I;let E=I/i;this._mixBufferRegion(g,Q,0,E,C)}this.cumulativeWeight=i}accumulateAdditive(A){let I=this.buffer,g=this.valueSize,C=g*this._addIndex;this.cumulativeWeightAdditive===0&&this._setIdentity(),this._mixBufferRegionAdditive(I,C,0,A,g),this.cumulativeWeightAdditive+=A}apply(A){let I=this.valueSize,g=this.buffer,C=A*I+I,Q=this.cumulativeWeight,i=this.cumulativeWeightAdditive,E=this.binding;if(this.cumulativeWeight=0,this.cumulativeWeightAdditive=0,Q<1){let o=I*this._origIndex;this._mixBufferRegion(g,C,o,1-Q,I)}i>0&&this._mixBufferRegionAdditive(g,C,this._addIndex*I,1,I);for(let o=I,t=I+I;o!==t;++o)if(g[o]!==g[o+I]){E.setValue(g,C);break}}saveOriginalState(){let A=this.binding,I=this.buffer,g=this.valueSize,C=g*this._origIndex;A.getValue(I,C);for(let Q=g,i=C;Q!==i;++Q)I[Q]=I[C+Q%g];this._setIdentity(),this.cumulativeWeight=0,this.cumulativeWeightAdditive=0}restoreOriginalState(){let A=this.valueSize*3;this.binding.setValue(this.buffer,A)}_setAdditiveIdentityNumeric(){let A=this._addIndex*this.valueSize,I=A+this.valueSize;for(let g=A;g<I;g++)this.buffer[g]=0}_setAdditiveIdentityQuaternion(){this._setAdditiveIdentityNumeric(),this.buffer[this._addIndex*this.valueSize+3]=1}_setAdditiveIdentityOther(){let A=this._origIndex*this.valueSize,I=this._addIndex*this.valueSize;for(let g=0;g<this.valueSize;g++)this.buffer[I+g]=this.buffer[A+g]}_select(A,I,g,C,Q){if(C>=.5)for(let i=0;i!==Q;++i)A[I+i]=A[g+i]}_slerp(A,I,g,C){MI.slerpFlat(A,I,A,I,A,g,C)}_slerpAdditive(A,I,g,C,Q){let i=this._workIndex*Q;MI.multiplyQuaternionsFlat(A,i,A,I,A,g),MI.slerpFlat(A,I,A,I,A,i,C)}_lerp(A,I,g,C,Q){let i=1-C;for(let E=0;E!==Q;++E){let o=I+E;A[o]=A[o]*i+A[g+E]*C}}_lerpAdditive(A,I,g,C,Q){for(let i=0;i!==Q;++i){let E=I+i;A[E]=A[E]+A[g+i]*C}}},ia="\\[\\]\\.:\\/",vc=new RegExp("["+ia+"]","g"),Ea="[^"+ia+"]",Pc="[^"+ia.replace("\\.","")+"]",Wc=/((?:WC+[\/:])*)/.source.replace("WC",Ea),jc=/(WCOD+)?/.source.replace("WCOD",Pc),Vc=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Ea),Xc=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Ea),zc=new RegExp("^"+Wc+jc+Vc+Xc+"$"),$c=["material","materials","bones","map"],Hs=class{constructor(A,I,g){let C=g||SI.parseTrackName(I);this._targetGroup=A,this._bindings=A.subscribe_(I,C)}getValue(A,I){this.bind();let g=this._targetGroup.nCachedObjects_,C=this._bindings[g];C!==void 0&&C.getValue(A,I)}setValue(A,I){let g=this._bindings;for(let C=this._targetGroup.nCachedObjects_,Q=g.length;C!==Q;++C)g[C].setValue(A,I)}bind(){let A=this._bindings;for(let I=this._targetGroup.nCachedObjects_,g=A.length;I!==g;++I)A[I].bind()}unbind(){let A=this._bindings;for(let I=this._targetGroup.nCachedObjects_,g=A.length;I!==g;++I)A[I].unbind()}},SI=class B{constructor(A,I,g){this.path=I,this.parsedPath=g||B.parseTrackName(I),this.node=B.findNode(A,this.parsedPath.nodeName),this.rootNode=A,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(A,I,g){return A&&A.isAnimationObjectGroup?new B.Composite(A,I,g):new B(A,I,g)}static sanitizeNodeName(A){return A.replace(/\s/g,"_").replace(vc,"")}static parseTrackName(A){let I=zc.exec(A);if(I===null)throw new Error("PropertyBinding: Cannot parse trackName: "+A);let g={nodeName:I[2],objectName:I[3],objectIndex:I[4],propertyName:I[5],propertyIndex:I[6]},C=g.nodeName&&g.nodeName.lastIndexOf(".");if(C!==void 0&&C!==-1){let Q=g.nodeName.substring(C+1);$c.indexOf(Q)!==-1&&(g.nodeName=g.nodeName.substring(0,C),g.objectName=Q)}if(g.propertyName===null||g.propertyName.length===0)throw new Error("PropertyBinding: can not parse propertyName from trackName: "+A);return g}static findNode(A,I){if(I===void 0||I===""||I==="."||I===-1||I===A.name||I===A.uuid)return A;if(A.skeleton){let g=A.skeleton.getBoneByName(I);if(g!==void 0)return g}if(A.children){let g=function(Q){for(let i=0;i<Q.length;i++){let E=Q[i];if(E.name===I||E.uuid===I)return E;let o=g(E.children);if(o)return o}return null},C=g(A.children);if(C)return C}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(A,I){A[I]=this.targetObject[this.propertyName]}_getValue_array(A,I){let g=this.resolvedProperty;for(let C=0,Q=g.length;C!==Q;++C)A[I++]=g[C]}_getValue_arrayElement(A,I){A[I]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(A,I){this.resolvedProperty.toArray(A,I)}_setValue_direct(A,I){this.targetObject[this.propertyName]=A[I]}_setValue_direct_setNeedsUpdate(A,I){this.targetObject[this.propertyName]=A[I],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(A,I){this.targetObject[this.propertyName]=A[I],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(A,I){let g=this.resolvedProperty;for(let C=0,Q=g.length;C!==Q;++C)g[C]=A[I++]}_setValue_array_setNeedsUpdate(A,I){let g=this.resolvedProperty;for(let C=0,Q=g.length;C!==Q;++C)g[C]=A[I++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(A,I){let g=this.resolvedProperty;for(let C=0,Q=g.length;C!==Q;++C)g[C]=A[I++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(A,I){this.resolvedProperty[this.propertyIndex]=A[I]}_setValue_arrayElement_setNeedsUpdate(A,I){this.resolvedProperty[this.propertyIndex]=A[I],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(A,I){this.resolvedProperty[this.propertyIndex]=A[I],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(A,I){this.resolvedProperty.fromArray(A,I)}_setValue_fromArray_setNeedsUpdate(A,I){this.resolvedProperty.fromArray(A,I),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(A,I){this.resolvedProperty.fromArray(A,I),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(A,I){this.bind(),this.getValue(A,I)}_setValue_unbound(A,I){this.bind(),this.setValue(A,I)}bind(){let A=this.node,I=this.parsedPath,g=I.objectName,C=I.propertyName,Q=I.propertyIndex;if(A||(A=B.findNode(this.rootNode,I.nodeName),this.node=A),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!A){console.warn("THREE.PropertyBinding: No target node found for track: "+this.path+".");return}if(g){let t=I.objectIndex;switch(g){case"materials":if(!A.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!A.material.materials){console.error("THREE.PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}A=A.material.materials;break;case"bones":if(!A.skeleton){console.error("THREE.PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}A=A.skeleton.bones;for(let e=0;e<A.length;e++)if(A[e].name===t){t=e;break}break;case"map":if("map"in A){A=A.map;break}if(!A.material){console.error("THREE.PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!A.material.map){console.error("THREE.PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}A=A.material.map;break;default:if(A[g]===void 0){console.error("THREE.PropertyBinding: Can not bind to objectName of node undefined.",this);return}A=A[g]}if(t!==void 0){if(A[t]===void 0){console.error("THREE.PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,A);return}A=A[t]}}let i=A[C];if(i===void 0){let t=I.nodeName;console.error("THREE.PropertyBinding: Trying to update property for track: "+t+"."+C+" but it wasn't found.",A);return}let E=this.Versioning.None;this.targetObject=A,A.isMaterial===!0?E=this.Versioning.NeedsUpdate:A.isObject3D===!0&&(E=this.Versioning.MatrixWorldNeedsUpdate);let o=this.BindingType.Direct;if(Q!==void 0){if(C==="morphTargetInfluences"){if(!A.geometry){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!A.geometry.morphAttributes){console.error("THREE.PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}A.morphTargetDictionary[Q]!==void 0&&(Q=A.morphTargetDictionary[Q])}o=this.BindingType.ArrayElement,this.resolvedProperty=i,this.propertyIndex=Q}else i.fromArray!==void 0&&i.toArray!==void 0?(o=this.BindingType.HasFromToArray,this.resolvedProperty=i):Array.isArray(i)?(o=this.BindingType.EntireArray,this.resolvedProperty=i):this.propertyName=C;this.getValue=this.GetterByBindingType[o],this.setValue=this.SetterByBindingTypeAndVersioning[o][E]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};SI.Composite=Hs;SI.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};SI.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};SI.prototype.GetterByBindingType=[SI.prototype._getValue_direct,SI.prototype._getValue_array,SI.prototype._getValue_arrayElement,SI.prototype._getValue_toArray];SI.prototype.SetterByBindingTypeAndVersioning=[[SI.prototype._setValue_direct,SI.prototype._setValue_direct_setNeedsUpdate,SI.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[SI.prototype._setValue_array,SI.prototype._setValue_array_setNeedsUpdate,SI.prototype._setValue_array_setMatrixWorldNeedsUpdate],[SI.prototype._setValue_arrayElement,SI.prototype._setValue_arrayElement_setNeedsUpdate,SI.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[SI.prototype._setValue_fromArray,SI.prototype._setValue_fromArray_setNeedsUpdate,SI.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var Dt=class{constructor(A,I,g=null,C=I.blendMode){this._mixer=A,this._clip=I,this._localRoot=g,this.blendMode=C;let Q=I.tracks,i=Q.length,E=new Array(i),o={endingStart:DB,endingEnd:DB};for(let t=0;t!==i;++t){let e=Q[t].createInterpolant(null);E[t]=e,e.settings=o}this._interpolantSettings=o,this._interpolants=E,this._propertyBindings=new Array(i),this._cacheIndex=null,this._byClipCacheIndex=null,this._timeScaleInterpolant=null,this._weightInterpolant=null,this.loop=cr,this._loopCount=-1,this._startTime=null,this.time=0,this.timeScale=1,this._effectiveTimeScale=1,this.weight=1,this._effectiveWeight=1,this.repetitions=1/0,this.paused=!1,this.enabled=!0,this.clampWhenFinished=!1,this.zeroSlopeAtStart=!0,this.zeroSlopeAtEnd=!0}play(){return this._mixer._activateAction(this),this}stop(){return this._mixer._deactivateAction(this),this.reset()}reset(){return this.paused=!1,this.enabled=!0,this.time=0,this._loopCount=-1,this._startTime=null,this.stopFading().stopWarping()}isRunning(){return this.enabled&&!this.paused&&this.timeScale!==0&&this._startTime===null&&this._mixer._isActiveAction(this)}isScheduled(){return this._mixer._isActiveAction(this)}startAt(A){return this._startTime=A,this}setLoop(A,I){return this.loop=A,this.repetitions=I,this}setEffectiveWeight(A){return this.weight=A,this._effectiveWeight=this.enabled?A:0,this.stopFading()}getEffectiveWeight(){return this._effectiveWeight}fadeIn(A){return this._scheduleFading(A,0,1)}fadeOut(A){return this._scheduleFading(A,1,0)}crossFadeFrom(A,I,g=!1){if(A.fadeOut(I),this.fadeIn(I),g===!0){let C=this._clip.duration,Q=A._clip.duration,i=Q/C,E=C/Q;A.warp(1,i,I),this.warp(E,1,I)}return this}crossFadeTo(A,I,g=!1){return A.crossFadeFrom(this,I,g)}stopFading(){let A=this._weightInterpolant;return A!==null&&(this._weightInterpolant=null,this._mixer._takeBackControlInterpolant(A)),this}setEffectiveTimeScale(A){return this.timeScale=A,this._effectiveTimeScale=this.paused?0:A,this.stopWarping()}getEffectiveTimeScale(){return this._effectiveTimeScale}setDuration(A){return this.timeScale=this._clip.duration/A,this.stopWarping()}syncWith(A){return this.time=A.time,this.timeScale=A.timeScale,this.stopWarping()}halt(A){return this.warp(this._effectiveTimeScale,0,A)}warp(A,I,g){let C=this._mixer,Q=C.time,i=this.timeScale,E=this._timeScaleInterpolant;E===null&&(E=C._lendControlInterpolant(),this._timeScaleInterpolant=E);let o=E.parameterPositions,t=E.sampleValues;return o[0]=Q,o[1]=Q+g,t[0]=A/i,t[1]=I/i,this}stopWarping(){let A=this._timeScaleInterpolant;return A!==null&&(this._timeScaleInterpolant=null,this._mixer._takeBackControlInterpolant(A)),this}getMixer(){return this._mixer}getClip(){return this._clip}getRoot(){return this._localRoot||this._mixer._root}_update(A,I,g,C){if(!this.enabled){this._updateWeight(A);return}let Q=this._startTime;if(Q!==null){let o=(A-Q)*g;o<0||g===0?I=0:(this._startTime=null,I=g*o)}I*=this._updateTimeScale(A);let i=this._updateTime(I),E=this._updateWeight(A);if(E>0){let o=this._interpolants,t=this._propertyBindings;switch(this.blendMode){case Sr:for(let e=0,s=o.length;e!==s;++e)o[e].evaluate(i),t[e].accumulateAdditive(E);break;case Qe:default:for(let e=0,s=o.length;e!==s;++e)o[e].evaluate(i),t[e].accumulate(C,E)}}}_updateWeight(A){let I=0;if(this.enabled){I=this.weight;let g=this._weightInterpolant;if(g!==null){let C=g.evaluate(A)[0];I*=C,A>g.parameterPositions[1]&&(this.stopFading(),C===0&&(this.enabled=!1))}}return this._effectiveWeight=I,I}_updateTimeScale(A){let I=0;if(!this.paused){I=this.timeScale;let g=this._timeScaleInterpolant;if(g!==null){let C=g.evaluate(A)[0];I*=C,A>g.parameterPositions[1]&&(this.stopWarping(),I===0?this.paused=!0:this.timeScale=I)}}return this._effectiveTimeScale=I,I}_updateTime(A){let I=this._clip.duration,g=this.loop,C=this.time+A,Q=this._loopCount,i=g===wr;if(A===0)return Q===-1?C:i&&(Q&1)===1?I-C:C;if(g===hr){Q===-1&&(this._loopCount=0,this._setEndings(!0,!0,!1));A:{if(C>=I)C=I;else if(C<0)C=0;else{this.time=C;break A}this.clampWhenFinished?this.paused=!0:this.enabled=!1,this.time=C,this._mixer.dispatchEvent({type:"finished",action:this,direction:A<0?-1:1})}}else{if(Q===-1&&(A>=0?(Q=0,this._setEndings(!0,this.repetitions===0,i)):this._setEndings(this.repetitions===0,!0,i)),C>=I||C<0){let E=Math.floor(C/I);C-=I*E,Q+=Math.abs(E);let o=this.repetitions-Q;if(o<=0)this.clampWhenFinished?this.paused=!0:this.enabled=!1,C=A>0?I:0,this.time=C,this._mixer.dispatchEvent({type:"finished",action:this,direction:A>0?1:-1});else{if(o===1){let t=A<0;this._setEndings(t,!t,i)}else this._setEndings(!1,!1,i);this._loopCount=Q,this.time=C,this._mixer.dispatchEvent({type:"loop",action:this,loopDelta:E})}}else this.time=C;if(i&&(Q&1)===1)return I-C}return C}_setEndings(A,I,g){let C=this._interpolantSettings;g?(C.endingStart=rB,C.endingEnd=rB):(A?C.endingStart=this.zeroSlopeAtStart?rB:DB:C.endingStart=qi,I?C.endingEnd=this.zeroSlopeAtEnd?rB:DB:C.endingEnd=qi)}_scheduleFading(A,I,g){let C=this._mixer,Q=C.time,i=this._weightInterpolant;i===null&&(i=C._lendControlInterpolant(),this._weightInterpolant=i);let E=i.parameterPositions,o=i.sampleValues;return E[0]=Q,o[0]=I,E[1]=Q+A,o[1]=g,this}},Aw=new Float32Array(1),tE=class extends BC{constructor(A){super(),this._root=A,this._initMemoryManager(),this._accuIndex=0,this.time=0,this.timeScale=1}_bindAction(A,I){let g=A._localRoot||this._root,C=A._clip.tracks,Q=C.length,i=A._propertyBindings,E=A._interpolants,o=g.uuid,t=this._bindingsByRootAndName,e=t[o];e===void 0&&(e={},t[o]=e);for(let s=0;s!==Q;++s){let a=C[s],n=a.name,c=e[n];if(c!==void 0)++c.referenceCount,i[s]=c;else{if(c=i[s],c!==void 0){c._cacheIndex===null&&(++c.referenceCount,this._addInactiveBinding(c,o,n));continue}let w=I&&I._propertyBindings[s].binding.parsedPath;c=new nt(SI.create(g,n,w),a.ValueTypeName,a.getValueSize()),++c.referenceCount,this._addInactiveBinding(c,o,n),i[s]=c}E[s].resultBuffer=c.buffer}}_activateAction(A){if(!this._isActiveAction(A)){if(A._cacheIndex===null){let g=(A._localRoot||this._root).uuid,C=A._clip.uuid,Q=this._actionsByClip[C];this._bindAction(A,Q&&Q.knownActions[0]),this._addInactiveAction(A,C,g)}let I=A._propertyBindings;for(let g=0,C=I.length;g!==C;++g){let Q=I[g];Q.useCount++===0&&(this._lendBinding(Q),Q.saveOriginalState())}this._lendAction(A)}}_deactivateAction(A){if(this._isActiveAction(A)){let I=A._propertyBindings;for(let g=0,C=I.length;g!==C;++g){let Q=I[g];--Q.useCount===0&&(Q.restoreOriginalState(),this._takeBackBinding(Q))}this._takeBackAction(A)}}_initMemoryManager(){this._actions=[],this._nActiveActions=0,this._actionsByClip={},this._bindings=[],this._nActiveBindings=0,this._bindingsByRootAndName={},this._controlInterpolants=[],this._nActiveControlInterpolants=0;let A=this;this.stats={actions:{get total(){return A._actions.length},get inUse(){return A._nActiveActions}},bindings:{get total(){return A._bindings.length},get inUse(){return A._nActiveBindings}},controlInterpolants:{get total(){return A._controlInterpolants.length},get inUse(){return A._nActiveControlInterpolants}}}}_isActiveAction(A){let I=A._cacheIndex;return I!==null&&I<this._nActiveActions}_addInactiveAction(A,I,g){let C=this._actions,Q=this._actionsByClip,i=Q[I];if(i===void 0)i={knownActions:[A],actionByRoot:{}},A._byClipCacheIndex=0,Q[I]=i;else{let E=i.knownActions;A._byClipCacheIndex=E.length,E.push(A)}A._cacheIndex=C.length,C.push(A),i.actionByRoot[g]=A}_removeInactiveAction(A){let I=this._actions,g=I[I.length-1],C=A._cacheIndex;g._cacheIndex=C,I[C]=g,I.pop(),A._cacheIndex=null;let Q=A._clip.uuid,i=this._actionsByClip,E=i[Q],o=E.knownActions,t=o[o.length-1],e=A._byClipCacheIndex;t._byClipCacheIndex=e,o[e]=t,o.pop(),A._byClipCacheIndex=null;let s=E.actionByRoot,a=(A._localRoot||this._root).uuid;delete s[a],o.length===0&&delete i[Q],this._removeInactiveBindingsForAction(A)}_removeInactiveBindingsForAction(A){let I=A._propertyBindings;for(let g=0,C=I.length;g!==C;++g){let Q=I[g];--Q.referenceCount===0&&this._removeInactiveBinding(Q)}}_lendAction(A){let I=this._actions,g=A._cacheIndex,C=this._nActiveActions++,Q=I[C];A._cacheIndex=C,I[C]=A,Q._cacheIndex=g,I[g]=Q}_takeBackAction(A){let I=this._actions,g=A._cacheIndex,C=--this._nActiveActions,Q=I[C];A._cacheIndex=C,I[C]=A,Q._cacheIndex=g,I[g]=Q}_addInactiveBinding(A,I,g){let C=this._bindingsByRootAndName,Q=this._bindings,i=C[I];i===void 0&&(i={},C[I]=i),i[g]=A,A._cacheIndex=Q.length,Q.push(A)}_removeInactiveBinding(A){let I=this._bindings,g=A.binding,C=g.rootNode.uuid,Q=g.path,i=this._bindingsByRootAndName,E=i[C],o=I[I.length-1],t=A._cacheIndex;o._cacheIndex=t,I[t]=o,I.pop(),delete E[Q],Object.keys(E).length===0&&delete i[C]}_lendBinding(A){let I=this._bindings,g=A._cacheIndex,C=this._nActiveBindings++,Q=I[C];A._cacheIndex=C,I[C]=A,Q._cacheIndex=g,I[g]=Q}_takeBackBinding(A){let I=this._bindings,g=A._cacheIndex,C=--this._nActiveBindings,Q=I[C];A._cacheIndex=C,I[C]=A,Q._cacheIndex=g,I[g]=Q}_lendControlInterpolant(){let A=this._controlInterpolants,I=this._nActiveControlInterpolants++,g=A[I];return g===void 0&&(g=new IE(new Float32Array(2),new Float32Array(2),1,Aw),g.__cacheIndex=I,A[I]=g),g}_takeBackControlInterpolant(A){let I=this._controlInterpolants,g=A.__cacheIndex,C=--this._nActiveControlInterpolants,Q=I[C];A.__cacheIndex=C,I[C]=A,Q.__cacheIndex=g,I[g]=Q}clipAction(A,I,g){let C=I||this._root,Q=C.uuid,i=typeof A=="string"?dC.findByName(C,A):A,E=i!==null?i.uuid:A,o=this._actionsByClip[E],t=null;if(g===void 0&&(i!==null?g=i.blendMode:g=Qe),o!==void 0){let s=o.actionByRoot[Q];if(s!==void 0&&s.blendMode===g)return s;t=o.knownActions[0],i===null&&(i=t._clip)}if(i===null)return null;let e=new Dt(this,i,I,g);return this._bindAction(e,t),this._addInactiveAction(e,E,Q),e}existingAction(A,I){let g=I||this._root,C=g.uuid,Q=typeof A=="string"?dC.findByName(g,A):A,i=Q?Q.uuid:A,E=this._actionsByClip[i];return E!==void 0&&E.actionByRoot[C]||null}stopAllAction(){let A=this._actions,I=this._nActiveActions;for(let g=I-1;g>=0;--g)A[g].stop();return this}update(A){A*=this.timeScale;let I=this._actions,g=this._nActiveActions,C=this.time+=A,Q=Math.sign(A),i=this._accuIndex^=1;for(let t=0;t!==g;++t)I[t]._update(C,A,Q,i);let E=this._bindings,o=this._nActiveBindings;for(let t=0;t!==o;++t)E[t].apply(i);return this}setTime(A){this.time=0;for(let I=0;I<this._actions.length;I++)this._actions[I].time=0;return this.update(A)}getRoot(){return this._root}uncacheClip(A){let I=this._actions,g=A.uuid,C=this._actionsByClip,Q=C[g];if(Q!==void 0){let i=Q.knownActions;for(let E=0,o=i.length;E!==o;++E){let t=i[E];this._deactivateAction(t);let e=t._cacheIndex,s=I[I.length-1];t._cacheIndex=null,t._byClipCacheIndex=null,s._cacheIndex=e,I[e]=s,I.pop(),this._removeInactiveBindingsForAction(t)}delete C[g]}}uncacheRoot(A){let I=A.uuid,g=this._actionsByClip;for(let i in g){let E=g[i].actionByRoot,o=E[I];o!==void 0&&(this._deactivateAction(o),this._removeInactiveAction(o))}let C=this._bindingsByRootAndName,Q=C[I];if(Q!==void 0)for(let i in Q){let E=Q[i];E.restoreOriginalState(),this._removeInactiveBinding(E)}}uncacheAction(A,I){let g=this.existingAction(A,I);g!==null&&(this._deactivateAction(g),this._removeInactiveAction(g))}};function oa(B,A,I,g){let C=Iw(g);switch(I){case Vs:return B*A;case Nt:return B*A/C.components*C.byteLength;case Ft:return B*A/C.components*C.byteLength;case zs:return B*A*2/C.components*C.byteLength;case Jt:return B*A*2/C.components*C.byteLength;case Xs:return B*A*3/C.components*C.byteLength;case Ng:return B*A*4/C.components*C.byteLength;case pt:return B*A*4/C.components*C.byteLength;case aE:case nE:return Math.floor((B+3)/4)*Math.floor((A+3)/4)*8;case DE:case rE:return Math.floor((B+3)/4)*Math.floor((A+3)/4)*16;case dt:case ft:return Math.max(B,16)*Math.max(A,8)/4;case Rt:case ut:return Math.max(B,8)*Math.max(A,8)/2;case Yt:case qt:return Math.floor((B+3)/4)*Math.floor((A+3)/4)*8;case Lt:return Math.floor((B+3)/4)*Math.floor((A+3)/4)*16;case mt:return Math.floor((B+3)/4)*Math.floor((A+3)/4)*16;case Ht:return Math.floor((B+4)/5)*Math.floor((A+3)/4)*16;case Tt:return Math.floor((B+4)/5)*Math.floor((A+4)/5)*16;case xt:return Math.floor((B+5)/6)*Math.floor((A+4)/5)*16;case bt:return Math.floor((B+5)/6)*Math.floor((A+5)/6)*16;case Ot:return Math.floor((B+7)/8)*Math.floor((A+4)/5)*16;case _t:return Math.floor((B+7)/8)*Math.floor((A+5)/6)*16;case Zt:return Math.floor((B+7)/8)*Math.floor((A+7)/8)*16;case vt:return Math.floor((B+9)/10)*Math.floor((A+4)/5)*16;case Pt:return Math.floor((B+9)/10)*Math.floor((A+5)/6)*16;case Wt:return Math.floor((B+9)/10)*Math.floor((A+7)/8)*16;case jt:return Math.floor((B+9)/10)*Math.floor((A+9)/10)*16;case Vt:return Math.floor((B+11)/12)*Math.floor((A+9)/10)*16;case Xt:return Math.floor((B+11)/12)*Math.floor((A+11)/12)*16;case zt:case $t:case Ae:return Math.ceil(B/4)*Math.ceil(A/4)*16;case Ie:case ge:return Math.ceil(B/4)*Math.ceil(A/4)*8;case Ce:case Be:return Math.ceil(B/4)*Math.ceil(A/4)*16}throw new Error(`Unable to determine texture byte length for ${I} format.`)}function Iw(B){switch(B){case zg:case vs:return{byteLength:1,components:1};case UQ:case Ps:case NQ:return{byteLength:2,components:1};case Kt:case Ut:return{byteLength:2,components:4};case eC:case Mt:case qg:return{byteLength:4,components:1};case Ws:case js:return{byteLength:4,components:3}}throw new Error(`Unknown texture type ${B}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"180"}}));typeof window<"u"&&(window.__THREE__?console.warn("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="180");/**
 * @license
 * Copyright 2010-2025 Three.js Authors
 * SPDX-License-Identifier: MIT
 */function Qh(){let B=null,A=!1,I=null,g=null;function C(Q,i){I(Q,i),g=B.requestAnimationFrame(C)}return{start:function(){A!==!0&&I!==null&&(g=B.requestAnimationFrame(C),A=!0)},stop:function(){B.cancelAnimationFrame(g),A=!1},setAnimationLoop:function(Q){I=Q},setContext:function(Q){B=Q}}}function Cw(B){let A=new WeakMap;function I(E,o){let t=E.array,e=E.usage,s=t.byteLength,a=B.createBuffer();B.bindBuffer(o,a),B.bufferData(o,t,e),E.onUploadCallback();let n;if(t instanceof Float32Array)n=B.FLOAT;else if(typeof Float16Array<"u"&&t instanceof Float16Array)n=B.HALF_FLOAT;else if(t instanceof Uint16Array)E.isFloat16BufferAttribute?n=B.HALF_FLOAT:n=B.UNSIGNED_SHORT;else if(t instanceof Int16Array)n=B.SHORT;else if(t instanceof Uint32Array)n=B.UNSIGNED_INT;else if(t instanceof Int32Array)n=B.INT;else if(t instanceof Int8Array)n=B.BYTE;else if(t instanceof Uint8Array)n=B.UNSIGNED_BYTE;else if(t instanceof Uint8ClampedArray)n=B.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+t);return{buffer:a,type:n,bytesPerElement:t.BYTES_PER_ELEMENT,version:E.version,size:s}}function g(E,o,t){let e=o.array,s=o.updateRanges;if(B.bindBuffer(t,E),s.length===0)B.bufferSubData(t,0,e);else{s.sort((n,c)=>n.start-c.start);let a=0;for(let n=1;n<s.length;n++){let c=s[a],w=s[n];w.start<=c.start+c.count+1?c.count=Math.max(c.count,w.start+w.count-c.start):(++a,s[a]=w)}s.length=a+1;for(let n=0,c=s.length;n<c;n++){let w=s[n];B.bufferSubData(t,w.start*e.BYTES_PER_ELEMENT,e,w.start,w.count)}o.clearUpdateRanges()}o.onUploadCallback()}function C(E){return E.isInterleavedBufferAttribute&&(E=E.data),A.get(E)}function Q(E){E.isInterleavedBufferAttribute&&(E=E.data);let o=A.get(E);o&&(B.deleteBuffer(o.buffer),A.delete(E))}function i(E,o){if(E.isInterleavedBufferAttribute&&(E=E.data),E.isGLBufferAttribute){let e=A.get(E);(!e||e.version<E.version)&&A.set(E,{buffer:E.buffer,type:E.type,bytesPerElement:E.elementSize,version:E.version});return}let t=A.get(E);if(t===void 0)A.set(E,I(E,o));else if(t.version<E.version){if(t.size!==E.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");g(t.buffer,E,o),t.version=E.version}}return{get:C,remove:Q,update:i}}var Bw=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Qw=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,iw=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Ew=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,ow=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,tw=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,ew=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	reflectedLight.indirectDiffuse *= ambientOcclusion;
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( USE_ENVMAP ) && defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		reflectedLight.indirectSpecular *= computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
	#endif
#endif`,sw=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,aw=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec3 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 ).rgb;
	}
#endif`,nw=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,Dw=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,rw=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,hw=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,cw=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,ww=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,Sw=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,lw=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,yw=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,Gw=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,kw=`#if defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#elif defined( USE_COLOR )
	diffuseColor.rgb *= vColor;
#endif`,Mw=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR )
	varying vec3 vColor;
#endif`,Kw=`#if defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec3 vColor;
#endif`,Uw=`#if defined( USE_COLOR_ALPHA )
	vColor = vec4( 1.0 );
#elif defined( USE_COLOR ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec3( 1.0 );
#endif
#ifdef USE_COLOR
	vColor *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.xyz *= instanceColor.xyz;
#endif
#ifdef USE_BATCHING_COLOR
	vec3 batchingColor = getBatchingColor( getIndirectIndex( gl_DrawID ) );
	vColor.xyz *= batchingColor.xyz;
#endif`,Nw=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
vec3 inverseTransformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( vec4( dir, 0.0 ) * matrix ).xyz );
}
mat3 transposeMat3( const in mat3 m ) {
	mat3 tmp;
	tmp[ 0 ] = vec3( m[ 0 ].x, m[ 1 ].x, m[ 2 ].x );
	tmp[ 1 ] = vec3( m[ 0 ].y, m[ 1 ].y, m[ 2 ].y );
	tmp[ 2 ] = vec3( m[ 0 ].z, m[ 1 ].z, m[ 2 ].z );
	return tmp;
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,Fw=`#ifdef ENVMAP_TYPE_CUBE_UV
	#define cubeUV_minMipLevel 4.0
	#define cubeUV_minTileSize 16.0
	float getFace( vec3 direction ) {
		vec3 absDirection = abs( direction );
		float face = - 1.0;
		if ( absDirection.x > absDirection.z ) {
			if ( absDirection.x > absDirection.y )
				face = direction.x > 0.0 ? 0.0 : 3.0;
			else
				face = direction.y > 0.0 ? 1.0 : 4.0;
		} else {
			if ( absDirection.z > absDirection.y )
				face = direction.z > 0.0 ? 2.0 : 5.0;
			else
				face = direction.y > 0.0 ? 1.0 : 4.0;
		}
		return face;
	}
	vec2 getUV( vec3 direction, float face ) {
		vec2 uv;
		if ( face == 0.0 ) {
			uv = vec2( direction.z, direction.y ) / abs( direction.x );
		} else if ( face == 1.0 ) {
			uv = vec2( - direction.x, - direction.z ) / abs( direction.y );
		} else if ( face == 2.0 ) {
			uv = vec2( - direction.x, direction.y ) / abs( direction.z );
		} else if ( face == 3.0 ) {
			uv = vec2( - direction.z, direction.y ) / abs( direction.x );
		} else if ( face == 4.0 ) {
			uv = vec2( - direction.x, direction.z ) / abs( direction.y );
		} else {
			uv = vec2( direction.x, direction.y ) / abs( direction.z );
		}
		return 0.5 * ( uv + 1.0 );
	}
	vec3 bilinearCubeUV( sampler2D envMap, vec3 direction, float mipInt ) {
		float face = getFace( direction );
		float filterInt = max( cubeUV_minMipLevel - mipInt, 0.0 );
		mipInt = max( mipInt, cubeUV_minMipLevel );
		float faceSize = exp2( mipInt );
		highp vec2 uv = getUV( direction, face ) * ( faceSize - 2.0 ) + 1.0;
		if ( face > 2.0 ) {
			uv.y += faceSize;
			face -= 3.0;
		}
		uv.x += face * faceSize;
		uv.x += filterInt * 3.0 * cubeUV_minTileSize;
		uv.y += 4.0 * ( exp2( CUBEUV_MAX_MIP ) - faceSize );
		uv.x *= CUBEUV_TEXEL_WIDTH;
		uv.y *= CUBEUV_TEXEL_HEIGHT;
		#ifdef texture2DGradEXT
			return texture2DGradEXT( envMap, uv, vec2( 0.0 ), vec2( 0.0 ) ).rgb;
		#else
			return texture2D( envMap, uv ).rgb;
		#endif
	}
	#define cubeUV_r0 1.0
	#define cubeUV_m0 - 2.0
	#define cubeUV_r1 0.8
	#define cubeUV_m1 - 1.0
	#define cubeUV_r4 0.4
	#define cubeUV_m4 2.0
	#define cubeUV_r5 0.305
	#define cubeUV_m5 3.0
	#define cubeUV_r6 0.21
	#define cubeUV_m6 4.0
	float roughnessToMip( float roughness ) {
		float mip = 0.0;
		if ( roughness >= cubeUV_r1 ) {
			mip = ( cubeUV_r0 - roughness ) * ( cubeUV_m1 - cubeUV_m0 ) / ( cubeUV_r0 - cubeUV_r1 ) + cubeUV_m0;
		} else if ( roughness >= cubeUV_r4 ) {
			mip = ( cubeUV_r1 - roughness ) * ( cubeUV_m4 - cubeUV_m1 ) / ( cubeUV_r1 - cubeUV_r4 ) + cubeUV_m1;
		} else if ( roughness >= cubeUV_r5 ) {
			mip = ( cubeUV_r4 - roughness ) * ( cubeUV_m5 - cubeUV_m4 ) / ( cubeUV_r4 - cubeUV_r5 ) + cubeUV_m4;
		} else if ( roughness >= cubeUV_r6 ) {
			mip = ( cubeUV_r5 - roughness ) * ( cubeUV_m6 - cubeUV_m5 ) / ( cubeUV_r5 - cubeUV_r6 ) + cubeUV_m5;
		} else {
			mip = - 2.0 * log2( 1.16 * roughness );		}
		return mip;
	}
	vec4 textureCubeUV( sampler2D envMap, vec3 sampleDir, float roughness ) {
		float mip = clamp( roughnessToMip( roughness ), cubeUV_m0, CUBEUV_MAX_MIP );
		float mipF = fract( mip );
		float mipInt = floor( mip );
		vec3 color0 = bilinearCubeUV( envMap, sampleDir, mipInt );
		if ( mipF == 0.0 ) {
			return vec4( color0, 1.0 );
		} else {
			vec3 color1 = bilinearCubeUV( envMap, sampleDir, mipInt + 1.0 );
			return vec4( mix( color0, color1, mipF ), 1.0 );
		}
	}
#endif`,Jw=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
	#ifdef FLIP_SIDED
		transformedTangent = - transformedTangent;
	#endif
#endif`,pw=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,Rw=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,dw=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,uw=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,fw="gl_FragColor = linearToOutputTexel( gl_FragColor );",Yw=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,qw=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * vec3( flipEnvMap * reflectVec.x, reflectVec.yz ) );
	#else
		vec4 envColor = vec4( 0.0 );
	#endif
	#ifdef ENVMAP_BLENDING_MULTIPLY
		outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
	#elif defined( ENVMAP_BLENDING_MIX )
		outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
	#elif defined( ENVMAP_BLENDING_ADD )
		outgoingLight += envColor.xyz * specularStrength * reflectivity;
	#endif
#endif`,Lw=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform float flipEnvMap;
	uniform mat3 envMapRotation;
	#ifdef ENVMAP_TYPE_CUBE
		uniform samplerCube envMap;
	#else
		uniform sampler2D envMap;
	#endif
	
#endif`,mw=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,Hw=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,Tw=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = inverseTransformDirection( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,xw=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,bw=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,Ow=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,_w=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,Zw=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( texture2D( gradientMap, coord ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,vw=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,Pw=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Ww=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,jw=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
#if defined( USE_LIGHT_PROBES )
	uniform vec3 lightProbe[ 9 ];
#endif
vec3 shGetIrradianceAt( in vec3 normal, in vec3 shCoefficients[ 9 ] ) {
	float x = normal.x, y = normal.y, z = normal.z;
	vec3 result = shCoefficients[ 0 ] * 0.886227;
	result += shCoefficients[ 1 ] * 2.0 * 0.511664 * y;
	result += shCoefficients[ 2 ] * 2.0 * 0.511664 * z;
	result += shCoefficients[ 3 ] * 2.0 * 0.511664 * x;
	result += shCoefficients[ 4 ] * 2.0 * 0.429043 * x * y;
	result += shCoefficients[ 5 ] * 2.0 * 0.429043 * y * z;
	result += shCoefficients[ 6 ] * ( 0.743125 * z * z - 0.247708 );
	result += shCoefficients[ 7 ] * 2.0 * 0.429043 * x * z;
	result += shCoefficients[ 8 ] * 0.429043 * ( x * x - y * y );
	return result;
}
vec3 getLightProbeIrradiance( const in vec3 lightProbe[ 9 ], const in vec3 normal ) {
	vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
	vec3 irradiance = shGetIrradianceAt( worldNormal, lightProbe );
	return irradiance;
}
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
#endif`,Vw=`#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_CUBE_UV
			vec3 worldNormal = inverseTransformDirection( normal, viewMatrix );
			vec4 envMapColor = textureCubeUV( envMap, envMapRotation * worldNormal, 1.0 );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_CUBE_UV
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, roughness * roughness) );
			reflectVec = inverseTransformDirection( reflectVec, viewMatrix );
			vec4 envMapColor = textureCubeUV( envMap, envMapRotation * reflectVec, roughness );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_CUBE_UV
				vec3 bentNormal = cross( bitangent, viewDir );
				bentNormal = normalize( cross( bentNormal, bitangent ) );
				bentNormal = normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
				return getIBLRadiance( viewDir, bentNormal, roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
#endif`,Xw=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,zw=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,$w=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,AS=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,IS=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb * ( 1.0 - metalnessFactor );
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.0525 );material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = mix( min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = mix( vec3( 0.04 ), diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.0525 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.07, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,gS=`struct PhysicalMaterial {
	vec3 diffuseColor;
	float roughness;
	vec3 specularColor;
	float specularF90;
	float dispersion;
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		float v = 0.5 / ( gv + gl );
		return saturate(v);
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = material.clearcoatRoughness;
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColor;
	float f90 = material.specularF90;
	float roughness = material.roughness;
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float V = V_GGX_SmithCorrelated_Anisotropic( material.alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( material.alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transposeMat3( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float a = roughness < 0.25 ? -339.2 * r2 + 161.4 * roughness - 25.9 : -8.48 * r2 + 14.3 * roughness - 9.95;
	float b = roughness < 0.25 ? 44.0 * r2 - 23.7 * roughness + 3.26 : 1.97 * r2 - 3.27 * roughness + 0.72;
	float DG = exp( a * dotNV + b ) + ( roughness < 0.25 ? 0.0 : 0.1 * ( roughness - 0.25 ) );
	return saturate( DG * RECIPROCAL_PI );
}
vec2 DFGApprox( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	const vec4 c0 = vec4( - 1, - 0.0275, - 0.572, 0.022 );
	const vec4 c1 = vec4( 1, 0.0425, 1.04, - 0.04 );
	vec4 r = roughness * c0 + c1;
	float a004 = min( r.x * r.x, exp2( - 9.28 * dotNV ) ) * r.x + r.y;
	vec2 fab = vec2( - 1.04, 1.04 ) * a004 + r.zw;
	return fab;
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	vec2 fab = DFGApprox( normal, viewDir, roughness );
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, const in float roughness, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	vec2 fab = DFGApprox( normal, viewDir, roughness );
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = texture2D( ltc_1, uv );
		vec4 t2 = texture2D( ltc_2, uv );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColor * t2.x + ( vec3( 1.0 ) - material.specularColor ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseColor * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
	#endif
	reflectedLight.directSpecular += irradiance * BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 irradiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	#ifdef USE_SHEEN
		sheenSpecularIndirect += irradiance * material.sheenColor * IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
	#endif
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	vec3 cosineWeightedIrradiance = irradiance * RECIPROCAL_PI;
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( geometryNormal, geometryViewDir, material.specularColor, material.specularF90, material.iridescence, material.iridescenceFresnel, material.roughness, singleScattering, multiScattering );
	#else
		computeMultiscattering( geometryNormal, geometryViewDir, material.specularColor, material.specularF90, material.roughness, singleScattering, multiScattering );
	#endif
	vec3 totalScattering = singleScattering + multiScattering;
	vec3 diffuse = material.diffuseColor * ( 1.0 - max( max( totalScattering.r, totalScattering.g ), totalScattering.b ) );
	reflectedLight.indirectSpecular += radiance * singleScattering;
	reflectedLight.indirectSpecular += multiScattering * cosineWeightedIrradiance;
	reflectedLight.indirectDiffuse += diffuse * cosineWeightedIrradiance;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}`,CS=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		material.iridescenceFresnel = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		material.iridescenceF0 = Schlick_to_F0( material.iridescenceFresnel, 1.0, dotNVi );
	}
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 iblIrradiance = vec3( 0.0 );
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if defined( USE_LIGHT_PROBES )
		irradiance += getLightProbeIrradiance( lightProbe, geometryNormal );
	#endif
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	vec3 radiance = vec3( 0.0 );
	vec3 clearcoatRadiance = vec3( 0.0 );
#endif`,BS=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( STANDARD ) && defined( ENVMAP_TYPE_CUBE_UV )
		iblIrradiance += getIBLIrradiance( geometryNormal );
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		radiance += getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,QS=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, iblIrradiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,iS=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,ES=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,oS=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,tS=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,eS=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,sS=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,aS=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,nS=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,DS=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,rS=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,hS=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,cS=`#if defined( USE_MORPHCOLORS )
	vColor *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,wS=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,SS=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,lS=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,yS=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#if defined( DOUBLE_SIDED ) && ! defined( FLAT_SHADED )
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#if defined( DOUBLE_SIDED ) && ! defined( FLAT_SHADED )
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,GS=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,kS=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,MS=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,KS=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
	#endif
#endif`,US=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,NS=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,FS=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,JS=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,pS=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,RS=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,dS=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	return depth * ( near - far ) - near;
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	return ( near * far ) / ( ( far - near ) * depth - far );
}`,uS=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,fS=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,YS=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,qS=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,LS=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,mS=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,HS=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform sampler2D pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	float texture2DCompare( sampler2D depths, vec2 uv, float compare ) {
		float depth = unpackRGBAToDepth( texture2D( depths, uv ) );
		#ifdef USE_REVERSED_DEPTH_BUFFER
			return step( depth, compare );
		#else
			return step( compare, depth );
		#endif
	}
	vec2 texture2DDistribution( sampler2D shadow, vec2 uv ) {
		return unpackRGBATo2Half( texture2D( shadow, uv ) );
	}
	float VSMShadow( sampler2D shadow, vec2 uv, float compare ) {
		float occlusion = 1.0;
		vec2 distribution = texture2DDistribution( shadow, uv );
		#ifdef USE_REVERSED_DEPTH_BUFFER
			float hard_shadow = step( distribution.x, compare );
		#else
			float hard_shadow = step( compare, distribution.x );
		#endif
		if ( hard_shadow != 1.0 ) {
			float distance = compare - distribution.x;
			float variance = max( 0.00000, distribution.y * distribution.y );
			float softness_probability = variance / (variance + distance * distance );			softness_probability = clamp( ( softness_probability - 0.3 ) / ( 0.95 - 0.3 ), 0.0, 1.0 );			occlusion = clamp( max( hard_shadow, softness_probability ), 0.0, 1.0 );
		}
		return occlusion;
	}
	float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
		float shadow = 1.0;
		shadowCoord.xyz /= shadowCoord.w;
		shadowCoord.z += shadowBias;
		bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
		bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
		if ( frustumTest ) {
		#if defined( SHADOWMAP_TYPE_PCF )
			vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
			float dx0 = - texelSize.x * shadowRadius;
			float dy0 = - texelSize.y * shadowRadius;
			float dx1 = + texelSize.x * shadowRadius;
			float dy1 = + texelSize.y * shadowRadius;
			float dx2 = dx0 / 2.0;
			float dy2 = dy0 / 2.0;
			float dx3 = dx1 / 2.0;
			float dy3 = dy1 / 2.0;
			shadow = (
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, dy0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, dy2 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx2, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx3, dy3 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx0, dy1 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( 0.0, dy1 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, shadowCoord.xy + vec2( dx1, dy1 ), shadowCoord.z )
			) * ( 1.0 / 17.0 );
		#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
			vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
			float dx = texelSize.x;
			float dy = texelSize.y;
			vec2 uv = shadowCoord.xy;
			vec2 f = fract( uv * shadowMapSize + 0.5 );
			uv -= f * texelSize;
			shadow = (
				texture2DCompare( shadowMap, uv, shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + vec2( dx, 0.0 ), shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + vec2( 0.0, dy ), shadowCoord.z ) +
				texture2DCompare( shadowMap, uv + texelSize, shadowCoord.z ) +
				mix( texture2DCompare( shadowMap, uv + vec2( -dx, 0.0 ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, 0.0 ), shadowCoord.z ),
					 f.x ) +
				mix( texture2DCompare( shadowMap, uv + vec2( -dx, dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, dy ), shadowCoord.z ),
					 f.x ) +
				mix( texture2DCompare( shadowMap, uv + vec2( 0.0, -dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( 0.0, 2.0 * dy ), shadowCoord.z ),
					 f.y ) +
				mix( texture2DCompare( shadowMap, uv + vec2( dx, -dy ), shadowCoord.z ),
					 texture2DCompare( shadowMap, uv + vec2( dx, 2.0 * dy ), shadowCoord.z ),
					 f.y ) +
				mix( mix( texture2DCompare( shadowMap, uv + vec2( -dx, -dy ), shadowCoord.z ),
						  texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, -dy ), shadowCoord.z ),
						  f.x ),
					 mix( texture2DCompare( shadowMap, uv + vec2( -dx, 2.0 * dy ), shadowCoord.z ),
						  texture2DCompare( shadowMap, uv + vec2( 2.0 * dx, 2.0 * dy ), shadowCoord.z ),
						  f.x ),
					 f.y )
			) * ( 1.0 / 9.0 );
		#elif defined( SHADOWMAP_TYPE_VSM )
			shadow = VSMShadow( shadowMap, shadowCoord.xy, shadowCoord.z );
		#else
			shadow = texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z );
		#endif
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	vec2 cubeToUV( vec3 v, float texelSizeY ) {
		vec3 absV = abs( v );
		float scaleToCube = 1.0 / max( absV.x, max( absV.y, absV.z ) );
		absV *= scaleToCube;
		v *= scaleToCube * ( 1.0 - 2.0 * texelSizeY );
		vec2 planar = v.xy;
		float almostATexel = 1.5 * texelSizeY;
		float almostOne = 1.0 - almostATexel;
		if ( absV.z >= almostOne ) {
			if ( v.z > 0.0 )
				planar.x = 4.0 - v.x;
		} else if ( absV.x >= almostOne ) {
			float signX = sign( v.x );
			planar.x = v.z * signX + 2.0 * signX;
		} else if ( absV.y >= almostOne ) {
			float signY = sign( v.y );
			planar.x = v.x + 2.0 * signY + 2.0;
			planar.y = v.z * signY - 2.0;
		}
		return vec2( 0.125, 0.25 ) * planar + vec2( 0.375, 0.75 );
	}
	float getPointShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		
		float lightToPositionLength = length( lightToPosition );
		if ( lightToPositionLength - shadowCameraFar <= 0.0 && lightToPositionLength - shadowCameraNear >= 0.0 ) {
			float dp = ( lightToPositionLength - shadowCameraNear ) / ( shadowCameraFar - shadowCameraNear );			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			vec2 texelSize = vec2( 1.0 ) / ( shadowMapSize * vec2( 4.0, 2.0 ) );
			#if defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_PCF_SOFT ) || defined( SHADOWMAP_TYPE_VSM )
				vec2 offset = vec2( - 1, 1 ) * shadowRadius * texelSize.y;
				shadow = (
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xyy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yyy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xyx, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yyx, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xxy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yxy, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.xxx, texelSize.y ), dp ) +
					texture2DCompare( shadowMap, cubeToUV( bd3D + offset.yxx, texelSize.y ), dp )
				) * ( 1.0 / 9.0 );
			#else
				shadow = texture2DCompare( shadowMap, cubeToUV( bd3D, texelSize.y ), dp );
			#endif
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
#endif`,TS=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,xS=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	vec3 shadowWorldNormal = inverseTransformDirection( transformedNormal, viewMatrix );
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,bS=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,OS=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,_S=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,ZS=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,vS=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,PS=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,WS=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,jS=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,VS=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,XS=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = inverseTransformDirection( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseColor, material.specularColor, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,zS=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,$S=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Al=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Il=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,gl=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,Cl=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,Bl=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Ql=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,il=`#ifdef ENVMAP_TYPE_CUBE
	uniform samplerCube envMap;
#elif defined( ENVMAP_TYPE_CUBE_UV )
	uniform sampler2D envMap;
#endif
uniform float flipEnvMap;
uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <cube_uv_reflection_fragment>
void main() {
	#ifdef ENVMAP_TYPE_CUBE
		vec4 texColor = textureCube( envMap, backgroundRotation * vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ) );
	#elif defined( ENVMAP_TYPE_CUBE_UV )
		vec4 texColor = textureCubeUV( envMap, backgroundRotation * vWorldDirection, backgroundBlurriness );
	#else
		vec4 texColor = vec4( 0.0, 0.0, 0.0, 1.0 );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,El=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,ol=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,tl=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,el=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,sl=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,al=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main () {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = packDepthToRGBA( dist );
}`,nl=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Dl=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,rl=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,hl=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,cl=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,wl=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Sl=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,ll=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,yl=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,Gl=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,kl=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,Ml=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <packing>
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( packNormalToRGB( normal ), diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,Kl=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Ul=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Nl=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,Fl=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <cube_uv_reflection_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
		float sheenEnergyComp = 1.0 - 0.157 * max3( material.sheenColor );
		outgoingLight = outgoingLight * sheenEnergyComp + sheenSpecularDirect + sheenSpecularIndirect;
	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Jl=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,pl=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <packing>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Rl=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,dl=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,ul=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,fl=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <packing>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,Yl=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,ql=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,VA={alphahash_fragment:Bw,alphahash_pars_fragment:Qw,alphamap_fragment:iw,alphamap_pars_fragment:Ew,alphatest_fragment:ow,alphatest_pars_fragment:tw,aomap_fragment:ew,aomap_pars_fragment:sw,batching_pars_vertex:aw,batching_vertex:nw,begin_vertex:Dw,beginnormal_vertex:rw,bsdfs:hw,iridescence_fragment:cw,bumpmap_pars_fragment:ww,clipping_planes_fragment:Sw,clipping_planes_pars_fragment:lw,clipping_planes_pars_vertex:yw,clipping_planes_vertex:Gw,color_fragment:kw,color_pars_fragment:Mw,color_pars_vertex:Kw,color_vertex:Uw,common:Nw,cube_uv_reflection_fragment:Fw,defaultnormal_vertex:Jw,displacementmap_pars_vertex:pw,displacementmap_vertex:Rw,emissivemap_fragment:dw,emissivemap_pars_fragment:uw,colorspace_fragment:fw,colorspace_pars_fragment:Yw,envmap_fragment:qw,envmap_common_pars_fragment:Lw,envmap_pars_fragment:mw,envmap_pars_vertex:Hw,envmap_physical_pars_fragment:Vw,envmap_vertex:Tw,fog_vertex:xw,fog_pars_vertex:bw,fog_fragment:Ow,fog_pars_fragment:_w,gradientmap_pars_fragment:Zw,lightmap_pars_fragment:vw,lights_lambert_fragment:Pw,lights_lambert_pars_fragment:Ww,lights_pars_begin:jw,lights_toon_fragment:Xw,lights_toon_pars_fragment:zw,lights_phong_fragment:$w,lights_phong_pars_fragment:AS,lights_physical_fragment:IS,lights_physical_pars_fragment:gS,lights_fragment_begin:CS,lights_fragment_maps:BS,lights_fragment_end:QS,logdepthbuf_fragment:iS,logdepthbuf_pars_fragment:ES,logdepthbuf_pars_vertex:oS,logdepthbuf_vertex:tS,map_fragment:eS,map_pars_fragment:sS,map_particle_fragment:aS,map_particle_pars_fragment:nS,metalnessmap_fragment:DS,metalnessmap_pars_fragment:rS,morphinstance_vertex:hS,morphcolor_vertex:cS,morphnormal_vertex:wS,morphtarget_pars_vertex:SS,morphtarget_vertex:lS,normal_fragment_begin:yS,normal_fragment_maps:GS,normal_pars_fragment:kS,normal_pars_vertex:MS,normal_vertex:KS,normalmap_pars_fragment:US,clearcoat_normal_fragment_begin:NS,clearcoat_normal_fragment_maps:FS,clearcoat_pars_fragment:JS,iridescence_pars_fragment:pS,opaque_fragment:RS,packing:dS,premultiplied_alpha_fragment:uS,project_vertex:fS,dithering_fragment:YS,dithering_pars_fragment:qS,roughnessmap_fragment:LS,roughnessmap_pars_fragment:mS,shadowmap_pars_fragment:HS,shadowmap_pars_vertex:TS,shadowmap_vertex:xS,shadowmask_pars_fragment:bS,skinbase_vertex:OS,skinning_pars_vertex:_S,skinning_vertex:ZS,skinnormal_vertex:vS,specularmap_fragment:PS,specularmap_pars_fragment:WS,tonemapping_fragment:jS,tonemapping_pars_fragment:VS,transmission_fragment:XS,transmission_pars_fragment:zS,uv_pars_fragment:$S,uv_pars_vertex:Al,uv_vertex:Il,worldpos_vertex:gl,background_vert:Cl,background_frag:Bl,backgroundCube_vert:Ql,backgroundCube_frag:il,cube_vert:El,cube_frag:ol,depth_vert:tl,depth_frag:el,distanceRGBA_vert:sl,distanceRGBA_frag:al,equirect_vert:nl,equirect_frag:Dl,linedashed_vert:rl,linedashed_frag:hl,meshbasic_vert:cl,meshbasic_frag:wl,meshlambert_vert:Sl,meshlambert_frag:ll,meshmatcap_vert:yl,meshmatcap_frag:Gl,meshnormal_vert:kl,meshnormal_frag:Ml,meshphong_vert:Kl,meshphong_frag:Ul,meshphysical_vert:Nl,meshphysical_frag:Fl,meshtoon_vert:Jl,meshtoon_frag:pl,points_vert:Rl,points_frag:dl,shadow_vert:ul,shadow_frag:fl,sprite_vert:Yl,sprite_frag:ql},aA={common:{diffuse:{value:new fA(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new _A},alphaMap:{value:null},alphaMapTransform:{value:new _A},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new _A}},envmap:{envMap:{value:null},envMapRotation:{value:new _A},flipEnvMap:{value:-1},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new _A}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new _A}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new _A},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new _A},normalScale:{value:new WA(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new _A},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new _A}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new _A}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new _A}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new fA(16777215)}},lights:{ambientLightColor:{value:[]},lightProbe:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMap:{value:[]},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotShadowMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMap:{value:[]},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null}},points:{diffuse:{value:new fA(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new _A},alphaTest:{value:0},uvTransform:{value:new _A}},sprite:{diffuse:{value:new fA(16777215)},opacity:{value:1},center:{value:new WA(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new _A},alphaMap:{value:null},alphaMapTransform:{value:new _A},alphaTest:{value:0}}},sC={basic:{uniforms:ig([aA.common,aA.specularmap,aA.envmap,aA.aomap,aA.lightmap,aA.fog]),vertexShader:VA.meshbasic_vert,fragmentShader:VA.meshbasic_frag},lambert:{uniforms:ig([aA.common,aA.specularmap,aA.envmap,aA.aomap,aA.lightmap,aA.emissivemap,aA.bumpmap,aA.normalmap,aA.displacementmap,aA.fog,aA.lights,{emissive:{value:new fA(0)}}]),vertexShader:VA.meshlambert_vert,fragmentShader:VA.meshlambert_frag},phong:{uniforms:ig([aA.common,aA.specularmap,aA.envmap,aA.aomap,aA.lightmap,aA.emissivemap,aA.bumpmap,aA.normalmap,aA.displacementmap,aA.fog,aA.lights,{emissive:{value:new fA(0)},specular:{value:new fA(1118481)},shininess:{value:30}}]),vertexShader:VA.meshphong_vert,fragmentShader:VA.meshphong_frag},standard:{uniforms:ig([aA.common,aA.envmap,aA.aomap,aA.lightmap,aA.emissivemap,aA.bumpmap,aA.normalmap,aA.displacementmap,aA.roughnessmap,aA.metalnessmap,aA.fog,aA.lights,{emissive:{value:new fA(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:VA.meshphysical_vert,fragmentShader:VA.meshphysical_frag},toon:{uniforms:ig([aA.common,aA.aomap,aA.lightmap,aA.emissivemap,aA.bumpmap,aA.normalmap,aA.displacementmap,aA.gradientmap,aA.fog,aA.lights,{emissive:{value:new fA(0)}}]),vertexShader:VA.meshtoon_vert,fragmentShader:VA.meshtoon_frag},matcap:{uniforms:ig([aA.common,aA.bumpmap,aA.normalmap,aA.displacementmap,aA.fog,{matcap:{value:null}}]),vertexShader:VA.meshmatcap_vert,fragmentShader:VA.meshmatcap_frag},points:{uniforms:ig([aA.points,aA.fog]),vertexShader:VA.points_vert,fragmentShader:VA.points_frag},dashed:{uniforms:ig([aA.common,aA.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:VA.linedashed_vert,fragmentShader:VA.linedashed_frag},depth:{uniforms:ig([aA.common,aA.displacementmap]),vertexShader:VA.depth_vert,fragmentShader:VA.depth_frag},normal:{uniforms:ig([aA.common,aA.bumpmap,aA.normalmap,aA.displacementmap,{opacity:{value:1}}]),vertexShader:VA.meshnormal_vert,fragmentShader:VA.meshnormal_frag},sprite:{uniforms:ig([aA.sprite,aA.fog]),vertexShader:VA.sprite_vert,fragmentShader:VA.sprite_frag},background:{uniforms:{uvTransform:{value:new _A},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:VA.background_vert,fragmentShader:VA.background_frag},backgroundCube:{uniforms:{envMap:{value:null},flipEnvMap:{value:-1},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new _A}},vertexShader:VA.backgroundCube_vert,fragmentShader:VA.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:VA.cube_vert,fragmentShader:VA.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:VA.equirect_vert,fragmentShader:VA.equirect_frag},distanceRGBA:{uniforms:ig([aA.common,aA.displacementmap,{referencePosition:{value:new f},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:VA.distanceRGBA_vert,fragmentShader:VA.distanceRGBA_frag},shadow:{uniforms:ig([aA.lights,aA.fog,{color:{value:new fA(0)},opacity:{value:1}}]),vertexShader:VA.shadow_vert,fragmentShader:VA.shadow_frag}};sC.physical={uniforms:ig([sC.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new _A},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new _A},clearcoatNormalScale:{value:new WA(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new _A},dispersion:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new _A},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new _A},sheen:{value:0},sheenColor:{value:new fA(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new _A},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new _A},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new _A},transmissionSamplerSize:{value:new WA},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new _A},attenuationDistance:{value:0},attenuationColor:{value:new fA(0)},specularColor:{value:new fA(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new _A},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new _A},anisotropyVector:{value:new WA},anisotropyMap:{value:null},anisotropyMapTransform:{value:new _A}}]),vertexShader:VA.meshphysical_vert,fragmentShader:VA.meshphysical_frag};var ie={r:0,b:0,g:0},dB=new rg,Ll=new YA;function ml(B,A,I,g,C,Q,i){let E=new fA(0),o=Q===!0?0:1,t,e,s=null,a=0,n=null;function c(l){let S=l.isScene===!0?l.background:null;return S&&S.isTexture&&(S=(l.backgroundBlurriness>0?I:A).get(S)),S}function w(l){let S=!1,U=c(l);U===null?r(E,o):U&&U.isColor&&(r(U,1),S=!0);let N=B.xr.getEnvironmentBlendMode();N==="additive"?g.buffers.color.setClear(0,0,0,1,i):N==="alpha-blend"&&g.buffers.color.setClear(0,0,0,0,i),(B.autoClear||S)&&(g.buffers.depth.setTest(!0),g.buffers.depth.setMask(!0),g.buffers.color.setMask(!0),B.clear(B.autoClearColor,B.autoClearDepth,B.autoClearStencil))}function h(l,S){let U=c(S);U&&(U.isCubeTexture||U.mapping===sE)?(e===void 0&&(e=new OI(new jC(1,1,1),new Ug({name:"BackgroundCubeMaterial",uniforms:RB(sC.backgroundCube.uniforms),vertexShader:sC.backgroundCube.vertexShader,fragmentShader:sC.backgroundCube.fragmentShader,side:ag,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),e.geometry.deleteAttribute("normal"),e.geometry.deleteAttribute("uv"),e.onBeforeRender=function(N,p,d){this.matrixWorld.copyPosition(d.matrixWorld)},Object.defineProperty(e.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),C.update(e)),dB.copy(S.backgroundRotation),dB.x*=-1,dB.y*=-1,dB.z*=-1,U.isCubeTexture&&U.isRenderTargetTexture===!1&&(dB.y*=-1,dB.z*=-1),e.material.uniforms.envMap.value=U,e.material.uniforms.flipEnvMap.value=U.isCubeTexture&&U.isRenderTargetTexture===!1?-1:1,e.material.uniforms.backgroundBlurriness.value=S.backgroundBlurriness,e.material.uniforms.backgroundIntensity.value=S.backgroundIntensity,e.material.uniforms.backgroundRotation.value.setFromMatrix4(Ll.makeRotationFromEuler(dB)),e.material.toneMapped=QI.getTransfer(U.colorSpace)!==rI,(s!==U||a!==U.version||n!==B.toneMapping)&&(e.material.needsUpdate=!0,s=U,a=U.version,n=B.toneMapping),e.layers.enableAll(),l.unshift(e,e.geometry,e.material,0,0,null)):U&&U.isTexture&&(t===void 0&&(t=new OI(new XC(2,2),new Ug({name:"BackgroundMaterial",uniforms:RB(sC.background.uniforms),vertexShader:sC.background.vertexShader,fragmentShader:sC.background.fragmentShader,side:Vg,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),t.geometry.deleteAttribute("normal"),Object.defineProperty(t.material,"map",{get:function(){return this.uniforms.t2D.value}}),C.update(t)),t.material.uniforms.t2D.value=U,t.material.uniforms.backgroundIntensity.value=S.backgroundIntensity,t.material.toneMapped=QI.getTransfer(U.colorSpace)!==rI,U.matrixAutoUpdate===!0&&U.updateMatrix(),t.material.uniforms.uvTransform.value.copy(U.matrix),(s!==U||a!==U.version||n!==B.toneMapping)&&(t.material.needsUpdate=!0,s=U,a=U.version,n=B.toneMapping),t.layers.enableAll(),l.unshift(t,t.geometry,t.material,0,0,null))}function r(l,S){l.getRGB(ie,Qa(B)),g.buffers.color.setClear(ie.r,ie.g,ie.b,S,i)}function k(){e!==void 0&&(e.geometry.dispose(),e.material.dispose(),e=void 0),t!==void 0&&(t.geometry.dispose(),t.material.dispose(),t=void 0)}return{getClearColor:function(){return E},setClearColor:function(l,S=1){E.set(l),o=S,r(E,o)},getClearAlpha:function(){return o},setClearAlpha:function(l){o=l,r(E,o)},render:w,addToRenderList:h,dispose:k}}function Hl(B,A){let I=B.getParameter(B.MAX_VERTEX_ATTRIBS),g={},C=a(null),Q=C,i=!1;function E(G,u,m,O,v){let X=!1,j=s(O,m,u);Q!==j&&(Q=j,t(Q.object)),X=n(G,O,m,v),X&&c(G,O,m,v),v!==null&&A.update(v,B.ELEMENT_ARRAY_BUFFER),(X||i)&&(i=!1,S(G,u,m,O),v!==null&&B.bindBuffer(B.ELEMENT_ARRAY_BUFFER,A.get(v).buffer))}function o(){return B.createVertexArray()}function t(G){return B.bindVertexArray(G)}function e(G){return B.deleteVertexArray(G)}function s(G,u,m){let O=m.wireframe===!0,v=g[G.id];v===void 0&&(v={},g[G.id]=v);let X=v[u.id];X===void 0&&(X={},v[u.id]=X);let j=X[O];return j===void 0&&(j=a(o()),X[O]=j),j}function a(G){let u=[],m=[],O=[];for(let v=0;v<I;v++)u[v]=0,m[v]=0,O[v]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:u,enabledAttributes:m,attributeDivisors:O,object:G,attributes:{},index:null}}function n(G,u,m,O){let v=Q.attributes,X=u.attributes,j=0,iA=m.getAttributes();for(let P in iA)if(iA[P].location>=0){let wA=v[P],FA=X[P];if(FA===void 0&&(P==="instanceMatrix"&&G.instanceMatrix&&(FA=G.instanceMatrix),P==="instanceColor"&&G.instanceColor&&(FA=G.instanceColor)),wA===void 0||wA.attribute!==FA||FA&&wA.data!==FA.data)return!0;j++}return Q.attributesNum!==j||Q.index!==O}function c(G,u,m,O){let v={},X=u.attributes,j=0,iA=m.getAttributes();for(let P in iA)if(iA[P].location>=0){let wA=X[P];wA===void 0&&(P==="instanceMatrix"&&G.instanceMatrix&&(wA=G.instanceMatrix),P==="instanceColor"&&G.instanceColor&&(wA=G.instanceColor));let FA={};FA.attribute=wA,wA&&wA.data&&(FA.data=wA.data),v[P]=FA,j++}Q.attributes=v,Q.attributesNum=j,Q.index=O}function w(){let G=Q.newAttributes;for(let u=0,m=G.length;u<m;u++)G[u]=0}function h(G){r(G,0)}function r(G,u){let m=Q.newAttributes,O=Q.enabledAttributes,v=Q.attributeDivisors;m[G]=1,O[G]===0&&(B.enableVertexAttribArray(G),O[G]=1),v[G]!==u&&(B.vertexAttribDivisor(G,u),v[G]=u)}function k(){let G=Q.newAttributes,u=Q.enabledAttributes;for(let m=0,O=u.length;m<O;m++)u[m]!==G[m]&&(B.disableVertexAttribArray(m),u[m]=0)}function l(G,u,m,O,v,X,j){j===!0?B.vertexAttribIPointer(G,u,m,v,X):B.vertexAttribPointer(G,u,m,O,v,X)}function S(G,u,m,O){w();let v=O.attributes,X=m.getAttributes(),j=u.defaultAttributeValues;for(let iA in X){let P=X[iA];if(P.location>=0){let eA=v[iA];if(eA===void 0&&(iA==="instanceMatrix"&&G.instanceMatrix&&(eA=G.instanceMatrix),iA==="instanceColor"&&G.instanceColor&&(eA=G.instanceColor)),eA!==void 0){let wA=eA.normalized,FA=eA.itemSize,XA=A.get(eA);if(XA===void 0)continue;let hA=XA.buffer,JA=XA.type,MA=XA.bytesPerElement,b=JA===B.INT||JA===B.UNSIGNED_INT||eA.gpuType===Mt;if(eA.isInterleavedBufferAttribute){let W=eA.data,IA=W.stride,sA=eA.offset;if(W.isInstancedInterleavedBuffer){for(let oA=0;oA<P.locationSize;oA++)r(P.location+oA,W.meshPerAttribute);G.isInstancedMesh!==!0&&O._maxInstanceCount===void 0&&(O._maxInstanceCount=W.meshPerAttribute*W.count)}else for(let oA=0;oA<P.locationSize;oA++)h(P.location+oA);B.bindBuffer(B.ARRAY_BUFFER,hA);for(let oA=0;oA<P.locationSize;oA++)l(P.location+oA,FA/P.locationSize,JA,wA,IA*MA,(sA+FA/P.locationSize*oA)*MA,b)}else{if(eA.isInstancedBufferAttribute){for(let W=0;W<P.locationSize;W++)r(P.location+W,eA.meshPerAttribute);G.isInstancedMesh!==!0&&O._maxInstanceCount===void 0&&(O._maxInstanceCount=eA.meshPerAttribute*eA.count)}else for(let W=0;W<P.locationSize;W++)h(P.location+W);B.bindBuffer(B.ARRAY_BUFFER,hA);for(let W=0;W<P.locationSize;W++)l(P.location+W,FA/P.locationSize,JA,wA,FA*MA,FA/P.locationSize*W*MA,b)}}else if(j!==void 0){let wA=j[iA];if(wA!==void 0)switch(wA.length){case 2:B.vertexAttrib2fv(P.location,wA);break;case 3:B.vertexAttrib3fv(P.location,wA);break;case 4:B.vertexAttrib4fv(P.location,wA);break;default:B.vertexAttrib1fv(P.location,wA)}}}}k()}function U(){d();for(let G in g){let u=g[G];for(let m in u){let O=u[m];for(let v in O)e(O[v].object),delete O[v];delete u[m]}delete g[G]}}function N(G){if(g[G.id]===void 0)return;let u=g[G.id];for(let m in u){let O=u[m];for(let v in O)e(O[v].object),delete O[v];delete u[m]}delete g[G.id]}function p(G){for(let u in g){let m=g[u];if(m[G.id]===void 0)continue;let O=m[G.id];for(let v in O)e(O[v].object),delete O[v];delete m[G.id]}}function d(){M(),i=!0,Q!==C&&(Q=C,t(Q.object))}function M(){C.geometry=null,C.program=null,C.wireframe=!1}return{setup:E,reset:d,resetDefaultState:M,dispose:U,releaseStatesOfGeometry:N,releaseStatesOfProgram:p,initAttributes:w,enableAttribute:h,disableUnusedAttributes:k}}function Tl(B,A,I){let g;function C(t){g=t}function Q(t,e){B.drawArrays(g,t,e),I.update(e,g,1)}function i(t,e,s){s!==0&&(B.drawArraysInstanced(g,t,e,s),I.update(e,g,s))}function E(t,e,s){if(s===0)return;A.get("WEBGL_multi_draw").multiDrawArraysWEBGL(g,t,0,e,0,s);let n=0;for(let c=0;c<s;c++)n+=e[c];I.update(n,g,1)}function o(t,e,s,a){if(s===0)return;let n=A.get("WEBGL_multi_draw");if(n===null)for(let c=0;c<t.length;c++)i(t[c],e[c],a[c]);else{n.multiDrawArraysInstancedWEBGL(g,t,0,e,0,a,0,s);let c=0;for(let w=0;w<s;w++)c+=e[w]*a[w];I.update(c,g,1)}}this.setMode=C,this.render=Q,this.renderInstances=i,this.renderMultiDraw=E,this.renderMultiDrawInstances=o}function xl(B,A,I,g){let C;function Q(){if(C!==void 0)return C;if(A.has("EXT_texture_filter_anisotropic")===!0){let p=A.get("EXT_texture_filter_anisotropic");C=B.getParameter(p.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else C=0;return C}function i(p){return!(p!==Ng&&g.convert(p)!==B.getParameter(B.IMPLEMENTATION_COLOR_READ_FORMAT))}function E(p){let d=p===NQ&&(A.has("EXT_color_buffer_half_float")||A.has("EXT_color_buffer_float"));return!(p!==zg&&g.convert(p)!==B.getParameter(B.IMPLEMENTATION_COLOR_READ_TYPE)&&p!==qg&&!d)}function o(p){if(p==="highp"){if(B.getShaderPrecisionFormat(B.VERTEX_SHADER,B.HIGH_FLOAT).precision>0&&B.getShaderPrecisionFormat(B.FRAGMENT_SHADER,B.HIGH_FLOAT).precision>0)return"highp";p="mediump"}return p==="mediump"&&B.getShaderPrecisionFormat(B.VERTEX_SHADER,B.MEDIUM_FLOAT).precision>0&&B.getShaderPrecisionFormat(B.FRAGMENT_SHADER,B.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let t=I.precision!==void 0?I.precision:"highp",e=o(t);e!==t&&(console.warn("THREE.WebGLRenderer:",t,"not supported, using",e,"instead."),t=e);let s=I.logarithmicDepthBuffer===!0,a=I.reversedDepthBuffer===!0&&A.has("EXT_clip_control"),n=B.getParameter(B.MAX_TEXTURE_IMAGE_UNITS),c=B.getParameter(B.MAX_VERTEX_TEXTURE_IMAGE_UNITS),w=B.getParameter(B.MAX_TEXTURE_SIZE),h=B.getParameter(B.MAX_CUBE_MAP_TEXTURE_SIZE),r=B.getParameter(B.MAX_VERTEX_ATTRIBS),k=B.getParameter(B.MAX_VERTEX_UNIFORM_VECTORS),l=B.getParameter(B.MAX_VARYING_VECTORS),S=B.getParameter(B.MAX_FRAGMENT_UNIFORM_VECTORS),U=c>0,N=B.getParameter(B.MAX_SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:Q,getMaxPrecision:o,textureFormatReadable:i,textureTypeReadable:E,precision:t,logarithmicDepthBuffer:s,reversedDepthBuffer:a,maxTextures:n,maxVertexTextures:c,maxTextureSize:w,maxCubemapSize:h,maxAttributes:r,maxVertexUniforms:k,maxVaryings:l,maxFragmentUniforms:S,vertexTextures:U,maxSamples:N}}function bl(B){let A=this,I=null,g=0,C=!1,Q=!1,i=new IC,E=new _A,o={value:null,needsUpdate:!1};this.uniform=o,this.numPlanes=0,this.numIntersection=0,this.init=function(s,a){let n=s.length!==0||a||g!==0||C;return C=a,g=s.length,n},this.beginShadows=function(){Q=!0,e(null)},this.endShadows=function(){Q=!1},this.setGlobalState=function(s,a){I=e(s,a,0)},this.setState=function(s,a,n){let c=s.clippingPlanes,w=s.clipIntersection,h=s.clipShadows,r=B.get(s);if(!C||c===null||c.length===0||Q&&!h)Q?e(null):t();else{let k=Q?0:g,l=k*4,S=r.clippingState||null;o.value=S,S=e(c,a,l,n);for(let U=0;U!==l;++U)S[U]=I[U];r.clippingState=S,this.numIntersection=w?this.numPlanes:0,this.numPlanes+=k}};function t(){o.value!==I&&(o.value=I,o.needsUpdate=g>0),A.numPlanes=g,A.numIntersection=0}function e(s,a,n,c){let w=s!==null?s.length:0,h=null;if(w!==0){if(h=o.value,c!==!0||h===null){let r=n+w*4,k=a.matrixWorldInverse;E.getNormalMatrix(k),(h===null||h.length<r)&&(h=new Float32Array(r));for(let l=0,S=n;l!==w;++l,S+=4)i.copy(s[l]).applyMatrix4(k,E),i.normal.toArray(h,S),h[S+3]=i.constant}o.value=h,o.needsUpdate=!0}return A.numPlanes=w,A.numIntersection=0,h}}function Ol(B){let A=new WeakMap;function I(i,E){return E===yt?i.mapping=FB:E===Gt&&(i.mapping=JB),i}function g(i){if(i&&i.isTexture){let E=i.mapping;if(E===yt||E===Gt)if(A.has(i)){let o=A.get(i).texture;return I(o,i.mapping)}else{let o=i.image;if(o&&o.height>0){let t=new It(o.height);return t.fromEquirectangularTexture(B,i),A.set(i,t),i.addEventListener("dispose",C),I(t.texture,i.mapping)}else return null}}return i}function C(i){let E=i.target;E.removeEventListener("dispose",C);let o=A.get(E);o!==void 0&&(A.delete(E),o.dispose())}function Q(){A=new WeakMap}return{get:g,dispose:Q}}var dQ=4,qr=[.125,.215,.35,.446,.526,.582],YB=20,ta=new uC,Lr=new fA,ea=null,sa=0,aa=0,na=!1,fB=(1+Math.sqrt(5))/2,RQ=1/fB,mr=[new f(-fB,RQ,0),new f(fB,RQ,0),new f(-RQ,0,fB),new f(RQ,0,fB),new f(0,fB,-RQ),new f(0,fB,RQ),new f(-1,1,-1),new f(1,1,-1),new f(-1,1,1),new f(1,1,1)],_l=new f,te=class{constructor(A){this._renderer=A,this._pingPongRenderTarget=null,this._lodMax=0,this._cubeSize=0,this._lodPlanes=[],this._sizeLods=[],this._sigmas=[],this._blurMaterial=null,this._cubemapMaterial=null,this._equirectMaterial=null,this._compileMaterial(this._blurMaterial)}fromScene(A,I=0,g=.1,C=100,Q={}){let{size:i=256,position:E=_l}=Q;ea=this._renderer.getRenderTarget(),sa=this._renderer.getActiveCubeFace(),aa=this._renderer.getActiveMipmapLevel(),na=this._renderer.xr.enabled,this._renderer.xr.enabled=!1,this._setSize(i);let o=this._allocateTargets();return o.depthBuffer=!0,this._sceneToCubeUV(A,g,C,o,E),I>0&&this._blur(o,0,0,I),this._applyPMREM(o),this._cleanup(o),o}fromEquirectangular(A,I=null){return this._fromTexture(A,I)}fromCubemap(A,I=null){return this._fromTexture(A,I)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=xr(),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=Tr(),this._compileMaterial(this._equirectMaterial))}dispose(){this._dispose(),this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose()}_setSize(A){this._lodMax=Math.floor(Math.log2(A)),this._cubeSize=Math.pow(2,this._lodMax)}_dispose(){this._blurMaterial!==null&&this._blurMaterial.dispose(),this._pingPongRenderTarget!==null&&this._pingPongRenderTarget.dispose();for(let A=0;A<this._lodPlanes.length;A++)this._lodPlanes[A].dispose()}_cleanup(A){this._renderer.setRenderTarget(ea,sa,aa),this._renderer.xr.enabled=na,A.scissorTest=!1,Ee(A,0,0,A.width,A.height)}_fromTexture(A,I){A.mapping===FB||A.mapping===JB?this._setSize(A.image.length===0?16:A.image[0].width||A.image[0].image.width):this._setSize(A.image.width/4),ea=this._renderer.getRenderTarget(),sa=this._renderer.getActiveCubeFace(),aa=this._renderer.getActiveMipmapLevel(),na=this._renderer.xr.enabled,this._renderer.xr.enabled=!1;let g=I||this._allocateTargets();return this._textureToCubeUV(A,g),this._applyPMREM(g),this._cleanup(g),g}_allocateTargets(){let A=3*Math.max(this._cubeSize,112),I=4*this._cubeSize,g={magFilter:eg,minFilter:eg,generateMipmaps:!1,type:NQ,format:Ng,colorSpace:Cg,depthBuffer:!1},C=Hr(A,I,g);if(this._pingPongRenderTarget===null||this._pingPongRenderTarget.width!==A||this._pingPongRenderTarget.height!==I){this._pingPongRenderTarget!==null&&this._dispose(),this._pingPongRenderTarget=Hr(A,I,g);let{_lodMax:Q}=this;({sizeLods:this._sizeLods,lodPlanes:this._lodPlanes,sigmas:this._sigmas}=Zl(Q)),this._blurMaterial=vl(Q,A,I)}return C}_compileMaterial(A){let I=new OI(this._lodPlanes[0],A);this._renderer.compile(I,ta)}_sceneToCubeUV(A,I,g,C,Q){let o=new $I(90,1,I,g),t=[1,-1,1,1,1,1],e=[1,1,1,-1,-1,-1],s=this._renderer,a=s.autoClear,n=s.toneMapping;s.getClearColor(Lr),s.toneMapping=qC,s.autoClear=!1,s.state.buffers.depth.getReversed()&&(s.setRenderTarget(C),s.clearDepth(),s.setRenderTarget(null));let w=new Kg({name:"PMREM.Background",side:ag,depthWrite:!1,depthTest:!1}),h=new OI(new jC,w),r=!1,k=A.background;k?k.isColor&&(w.color.copy(k),A.background=null,r=!0):(w.color.copy(Lr),r=!0);for(let l=0;l<6;l++){let S=l%3;S===0?(o.up.set(0,t[l],0),o.position.set(Q.x,Q.y,Q.z),o.lookAt(Q.x+e[l],Q.y,Q.z)):S===1?(o.up.set(0,0,t[l]),o.position.set(Q.x,Q.y,Q.z),o.lookAt(Q.x,Q.y+e[l],Q.z)):(o.up.set(0,t[l],0),o.position.set(Q.x,Q.y,Q.z),o.lookAt(Q.x,Q.y,Q.z+e[l]));let U=this._cubeSize;Ee(C,S*U,l>2?U:0,U,U),s.setRenderTarget(C),r&&s.render(h,o),s.render(A,o)}h.geometry.dispose(),h.material.dispose(),s.toneMapping=n,s.autoClear=a,A.background=k}_textureToCubeUV(A,I){let g=this._renderer,C=A.mapping===FB||A.mapping===JB;C?(this._cubemapMaterial===null&&(this._cubemapMaterial=xr()),this._cubemapMaterial.uniforms.flipEnvMap.value=A.isRenderTargetTexture===!1?-1:1):this._equirectMaterial===null&&(this._equirectMaterial=Tr());let Q=C?this._cubemapMaterial:this._equirectMaterial,i=new OI(this._lodPlanes[0],Q),E=Q.uniforms;E.envMap.value=A;let o=this._cubeSize;Ee(I,0,0,3*o,2*o),g.setRenderTarget(I),g.render(i,ta)}_applyPMREM(A){let I=this._renderer,g=I.autoClear;I.autoClear=!1;let C=this._lodPlanes.length;for(let Q=1;Q<C;Q++){let i=Math.sqrt(this._sigmas[Q]*this._sigmas[Q]-this._sigmas[Q-1]*this._sigmas[Q-1]),E=mr[(C-Q-1)%mr.length];this._blur(A,Q-1,Q,i,E)}I.autoClear=g}_blur(A,I,g,C,Q){let i=this._pingPongRenderTarget;this._halfBlur(A,i,I,g,C,"latitudinal",Q),this._halfBlur(i,A,g,g,C,"longitudinal",Q)}_halfBlur(A,I,g,C,Q,i,E){let o=this._renderer,t=this._blurMaterial;i!=="latitudinal"&&i!=="longitudinal"&&console.error("blur direction must be either latitudinal or longitudinal!");let e=3,s=new OI(this._lodPlanes[C],t),a=t.uniforms,n=this._sizeLods[g]-1,c=isFinite(Q)?Math.PI/(2*n):2*Math.PI/(2*YB-1),w=Q/c,h=isFinite(Q)?1+Math.floor(e*w):YB;h>YB&&console.warn(`sigmaRadians, ${Q}, is too large and will clip, as it requested ${h} samples when the maximum is set to ${YB}`);let r=[],k=0;for(let p=0;p<YB;++p){let d=p/w,M=Math.exp(-d*d/2);r.push(M),p===0?k+=M:p<h&&(k+=2*M)}for(let p=0;p<r.length;p++)r[p]=r[p]/k;a.envMap.value=A.texture,a.samples.value=h,a.weights.value=r,a.latitudinal.value=i==="latitudinal",E&&(a.poleAxis.value=E);let{_lodMax:l}=this;a.dTheta.value=c,a.mipInt.value=l-g;let S=this._sizeLods[C],U=3*S*(C>l-dQ?C-l+dQ:0),N=4*(this._cubeSize-S);Ee(I,U,N,3*S,2*S),o.setRenderTarget(I),o.render(s,ta)}};function Zl(B){let A=[],I=[],g=[],C=B,Q=B-dQ+1+qr.length;for(let i=0;i<Q;i++){let E=Math.pow(2,C);I.push(E);let o=1/E;i>B-dQ?o=qr[i-B+dQ-1]:i===0&&(o=0),g.push(o);let t=1/(E-2),e=-t,s=1+t,a=[e,e,s,e,s,s,e,e,s,s,e,s],n=6,c=6,w=3,h=2,r=1,k=new Float32Array(w*c*n),l=new Float32Array(h*c*n),S=new Float32Array(r*c*n);for(let N=0;N<n;N++){let p=N%3*2/3-1,d=N>2?0:-1,M=[p,d,0,p+2/3,d,0,p+2/3,d+1,0,p,d,0,p+2/3,d+1,0,p,d+1,0];k.set(M,w*c*N),l.set(a,h*c*N);let G=[N,N,N,N,N,N];S.set(G,r*c*N)}let U=new vI;U.setAttribute("position",new bI(k,w)),U.setAttribute("uv",new bI(l,h)),U.setAttribute("faceIndex",new bI(S,r)),A.push(U),C>dQ&&C--}return{lodPlanes:A,sizeLods:I,sigmas:g}}function Hr(B,A,I){let g=new fg(B,A,I);return g.texture.mapping=sE,g.texture.name="PMREM.cubeUv",g.scissorTest=!0,g}function Ee(B,A,I,g,C){B.viewport.set(A,I,g,C),B.scissor.set(A,I,g,C)}function vl(B,A,I){let g=new Float32Array(YB),C=new f(0,1,0);return new Ug({name:"SphericalGaussianBlur",defines:{n:YB,CUBEUV_TEXEL_WIDTH:1/A,CUBEUV_TEXEL_HEIGHT:1/I,CUBEUV_MAX_MIP:`${B}.0`},uniforms:{envMap:{value:null},samples:{value:1},weights:{value:g},latitudinal:{value:!1},dTheta:{value:0},mipInt:{value:0},poleAxis:{value:C}},vertexShader:ka(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			varying vec3 vOutputDirection;

			uniform sampler2D envMap;
			uniform int samples;
			uniform float weights[ n ];
			uniform bool latitudinal;
			uniform float dTheta;
			uniform float mipInt;
			uniform vec3 poleAxis;

			#define ENVMAP_TYPE_CUBE_UV
			#include <cube_uv_reflection_fragment>

			vec3 getSample( float theta, vec3 axis ) {

				float cosTheta = cos( theta );
				// Rodrigues' axis-angle rotation
				vec3 sampleDirection = vOutputDirection * cosTheta
					+ cross( axis, vOutputDirection ) * sin( theta )
					+ axis * dot( axis, vOutputDirection ) * ( 1.0 - cosTheta );

				return bilinearCubeUV( envMap, sampleDirection, mipInt );

			}

			void main() {

				vec3 axis = latitudinal ? poleAxis : cross( poleAxis, vOutputDirection );

				if ( all( equal( axis, vec3( 0.0 ) ) ) ) {

					axis = vec3( vOutputDirection.z, 0.0, - vOutputDirection.x );

				}

				axis = normalize( axis );

				gl_FragColor = vec4( 0.0, 0.0, 0.0, 1.0 );
				gl_FragColor.rgb += weights[ 0 ] * getSample( 0.0, axis );

				for ( int i = 1; i < n; i++ ) {

					if ( i >= samples ) {

						break;

					}

					float theta = dTheta * float( i );
					gl_FragColor.rgb += weights[ i ] * getSample( -1.0 * theta, axis );
					gl_FragColor.rgb += weights[ i ] * getSample( theta, axis );

				}

			}
		`,blending:YC,depthTest:!1,depthWrite:!1})}function Tr(){return new Ug({name:"EquirectangularToCubeUV",uniforms:{envMap:{value:null}},vertexShader:ka(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			varying vec3 vOutputDirection;

			uniform sampler2D envMap;

			#include <common>

			void main() {

				vec3 outputDirection = normalize( vOutputDirection );
				vec2 uv = equirectUv( outputDirection );

				gl_FragColor = vec4( texture2D ( envMap, uv ).rgb, 1.0 );

			}
		`,blending:YC,depthTest:!1,depthWrite:!1})}function xr(){return new Ug({name:"CubemapToCubeUV",uniforms:{envMap:{value:null},flipEnvMap:{value:-1}},vertexShader:ka(),fragmentShader:`

			precision mediump float;
			precision mediump int;

			uniform float flipEnvMap;

			varying vec3 vOutputDirection;

			uniform samplerCube envMap;

			void main() {

				gl_FragColor = textureCube( envMap, vec3( flipEnvMap * vOutputDirection.x, vOutputDirection.yz ) );

			}
		`,blending:YC,depthTest:!1,depthWrite:!1})}function ka(){return`

		precision mediump float;
		precision mediump int;

		attribute float faceIndex;

		varying vec3 vOutputDirection;

		// RH coordinate system; PMREM face-indexing convention
		vec3 getDirection( vec2 uv, float face ) {

			uv = 2.0 * uv - 1.0;

			vec3 direction = vec3( uv, 1.0 );

			if ( face == 0.0 ) {

				direction = direction.zyx; // ( 1, v, u ) pos x

			} else if ( face == 1.0 ) {

				direction = direction.xzy;
				direction.xz *= -1.0; // ( -u, 1, -v ) pos y

			} else if ( face == 2.0 ) {

				direction.x *= -1.0; // ( -u, v, 1 ) pos z

			} else if ( face == 3.0 ) {

				direction = direction.zyx;
				direction.xz *= -1.0; // ( -1, v, -u ) neg x

			} else if ( face == 4.0 ) {

				direction = direction.xzy;
				direction.xy *= -1.0; // ( -u, -1, v ) neg y

			} else if ( face == 5.0 ) {

				direction.z *= -1.0; // ( u, v, -1 ) neg z

			}

			return direction;

		}

		void main() {

			vOutputDirection = getDirection( uv, faceIndex );
			gl_Position = vec4( position, 1.0 );

		}
	`}function Pl(B){let A=new WeakMap,I=null;function g(E){if(E&&E.isTexture){let o=E.mapping,t=o===yt||o===Gt,e=o===FB||o===JB;if(t||e){let s=A.get(E),a=s!==void 0?s.texture.pmremVersion:0;if(E.isRenderTargetTexture&&E.pmremVersion!==a)return I===null&&(I=new te(B)),s=t?I.fromEquirectangular(E,s):I.fromCubemap(E,s),s.texture.pmremVersion=E.pmremVersion,A.set(E,s),s.texture;if(s!==void 0)return s.texture;{let n=E.image;return t&&n&&n.height>0||e&&n&&C(n)?(I===null&&(I=new te(B)),s=t?I.fromEquirectangular(E):I.fromCubemap(E),s.texture.pmremVersion=E.pmremVersion,A.set(E,s),E.addEventListener("dispose",Q),s.texture):null}}}return E}function C(E){let o=0,t=6;for(let e=0;e<t;e++)E[e]!==void 0&&o++;return o===t}function Q(E){let o=E.target;o.removeEventListener("dispose",Q);let t=A.get(o);t!==void 0&&(A.delete(o),t.dispose())}function i(){A=new WeakMap,I!==null&&(I.dispose(),I=null)}return{get:g,dispose:i}}function Wl(B){let A={};function I(g){if(A[g]!==void 0)return A[g];let C;switch(g){case"WEBGL_depth_texture":C=B.getExtension("WEBGL_depth_texture")||B.getExtension("MOZ_WEBGL_depth_texture")||B.getExtension("WEBKIT_WEBGL_depth_texture");break;case"EXT_texture_filter_anisotropic":C=B.getExtension("EXT_texture_filter_anisotropic")||B.getExtension("MOZ_EXT_texture_filter_anisotropic")||B.getExtension("WEBKIT_EXT_texture_filter_anisotropic");break;case"WEBGL_compressed_texture_s3tc":C=B.getExtension("WEBGL_compressed_texture_s3tc")||B.getExtension("MOZ_WEBGL_compressed_texture_s3tc")||B.getExtension("WEBKIT_WEBGL_compressed_texture_s3tc");break;case"WEBGL_compressed_texture_pvrtc":C=B.getExtension("WEBGL_compressed_texture_pvrtc")||B.getExtension("WEBKIT_WEBGL_compressed_texture_pvrtc");break;default:C=B.getExtension(g)}return A[g]=C,C}return{has:function(g){return I(g)!==null},init:function(){I("EXT_color_buffer_float"),I("WEBGL_clip_cull_distance"),I("OES_texture_float_linear"),I("EXT_color_buffer_half_float"),I("WEBGL_multisampled_render_to_texture"),I("WEBGL_render_shared_exponent")},get:function(g){let C=I(g);return C===null&&sQ("THREE.WebGLRenderer: "+g+" extension not supported."),C}}}function jl(B,A,I,g){let C={},Q=new WeakMap;function i(s){let a=s.target;a.index!==null&&A.remove(a.index);for(let c in a.attributes)A.remove(a.attributes[c]);a.removeEventListener("dispose",i),delete C[a.id];let n=Q.get(a);n&&(A.remove(n),Q.delete(a)),g.releaseStatesOfGeometry(a),a.isInstancedBufferGeometry===!0&&delete a._maxInstanceCount,I.memory.geometries--}function E(s,a){return C[a.id]===!0||(a.addEventListener("dispose",i),C[a.id]=!0,I.memory.geometries++),a}function o(s){let a=s.attributes;for(let n in a)A.update(a[n],B.ARRAY_BUFFER)}function t(s){let a=[],n=s.index,c=s.attributes.position,w=0;if(n!==null){let k=n.array;w=n.version;for(let l=0,S=k.length;l<S;l+=3){let U=k[l+0],N=k[l+1],p=k[l+2];a.push(U,N,N,p,p,U)}}else if(c!==void 0){let k=c.array;w=c.version;for(let l=0,S=k.length/3-1;l<S;l+=3){let U=l+0,N=l+1,p=l+2;a.push(U,N,N,p,p,U)}}else return;let h=new(Ba(a)?bi:xi)(a,1);h.version=w;let r=Q.get(s);r&&A.remove(r),Q.set(s,h)}function e(s){let a=Q.get(s);if(a){let n=s.index;n!==null&&a.version<n.version&&t(s)}else t(s);return Q.get(s)}return{get:E,update:o,getWireframeAttribute:e}}function Vl(B,A,I){let g;function C(a){g=a}let Q,i;function E(a){Q=a.type,i=a.bytesPerElement}function o(a,n){B.drawElements(g,n,Q,a*i),I.update(n,g,1)}function t(a,n,c){c!==0&&(B.drawElementsInstanced(g,n,Q,a*i,c),I.update(n,g,c))}function e(a,n,c){if(c===0)return;A.get("WEBGL_multi_draw").multiDrawElementsWEBGL(g,n,0,Q,a,0,c);let h=0;for(let r=0;r<c;r++)h+=n[r];I.update(h,g,1)}function s(a,n,c,w){if(c===0)return;let h=A.get("WEBGL_multi_draw");if(h===null)for(let r=0;r<a.length;r++)t(a[r]/i,n[r],w[r]);else{h.multiDrawElementsInstancedWEBGL(g,n,0,Q,a,0,w,0,c);let r=0;for(let k=0;k<c;k++)r+=n[k]*w[k];I.update(r,g,1)}}this.setMode=C,this.setIndex=E,this.render=o,this.renderInstances=t,this.renderMultiDraw=e,this.renderMultiDrawInstances=s}function Xl(B){let A={geometries:0,textures:0},I={frame:0,calls:0,triangles:0,points:0,lines:0};function g(Q,i,E){switch(I.calls++,i){case B.TRIANGLES:I.triangles+=E*(Q/3);break;case B.LINES:I.lines+=E*(Q/2);break;case B.LINE_STRIP:I.lines+=E*(Q-1);break;case B.LINE_LOOP:I.lines+=E*Q;break;case B.POINTS:I.points+=E*Q;break;default:console.error("THREE.WebGLInfo: Unknown draw mode:",i);break}}function C(){I.calls=0,I.triangles=0,I.points=0,I.lines=0}return{memory:A,render:I,programs:null,autoReset:!0,reset:C,update:g}}function zl(B,A,I){let g=new WeakMap,C=new tI;function Q(i,E,o){let t=i.morphTargetInfluences,e=E.morphAttributes.position||E.morphAttributes.normal||E.morphAttributes.color,s=e!==void 0?e.length:0,a=g.get(E);if(a===void 0||a.count!==s){let M=function(){p.dispose(),g.delete(E),E.removeEventListener("dispose",M)};a!==void 0&&a.texture.dispose();let n=E.morphAttributes.position!==void 0,c=E.morphAttributes.normal!==void 0,w=E.morphAttributes.color!==void 0,h=E.morphAttributes.position||[],r=E.morphAttributes.normal||[],k=E.morphAttributes.color||[],l=0;n===!0&&(l=1),c===!0&&(l=2),w===!0&&(l=3);let S=E.attributes.position.count*l,U=1;S>A.maxTextureSize&&(U=Math.ceil(S/A.maxTextureSize),S=A.maxTextureSize);let N=new Float32Array(S*U*4*s),p=new Hi(N,S,U,s);p.type=qg,p.needsUpdate=!0;let d=l*4;for(let G=0;G<s;G++){let u=h[G],m=r[G],O=k[G],v=S*U*4*G;for(let X=0;X<u.count;X++){let j=X*d;n===!0&&(C.fromBufferAttribute(u,X),N[v+j+0]=C.x,N[v+j+1]=C.y,N[v+j+2]=C.z,N[v+j+3]=0),c===!0&&(C.fromBufferAttribute(m,X),N[v+j+4]=C.x,N[v+j+5]=C.y,N[v+j+6]=C.z,N[v+j+7]=0),w===!0&&(C.fromBufferAttribute(O,X),N[v+j+8]=C.x,N[v+j+9]=C.y,N[v+j+10]=C.z,N[v+j+11]=O.itemSize===4?C.w:1)}}a={count:s,texture:p,size:new WA(S,U)},g.set(E,a),E.addEventListener("dispose",M)}if(i.isInstancedMesh===!0&&i.morphTexture!==null)o.getUniforms().setValue(B,"morphTexture",i.morphTexture,I);else{let n=0;for(let w=0;w<t.length;w++)n+=t[w];let c=E.morphTargetsRelative?1:1-n;o.getUniforms().setValue(B,"morphTargetBaseInfluence",c),o.getUniforms().setValue(B,"morphTargetInfluences",t)}o.getUniforms().setValue(B,"morphTargetsTexture",a.texture,I),o.getUniforms().setValue(B,"morphTargetsTextureSize",a.size)}return{update:Q}}function $l(B,A,I,g){let C=new WeakMap;function Q(o){let t=g.render.frame,e=o.geometry,s=A.get(o,e);if(C.get(s)!==t&&(A.update(s),C.set(s,t)),o.isInstancedMesh&&(o.hasEventListener("dispose",E)===!1&&o.addEventListener("dispose",E),C.get(o)!==t&&(I.update(o.instanceMatrix,B.ARRAY_BUFFER),o.instanceColor!==null&&I.update(o.instanceColor,B.ARRAY_BUFFER),C.set(o,t))),o.isSkinnedMesh){let a=o.skeleton;C.get(a)!==t&&(a.update(),C.set(a,t))}return s}function i(){C=new WeakMap}function E(o){let t=o.target;t.removeEventListener("dispose",E),I.remove(t.instanceMatrix),t.instanceColor!==null&&I.remove(t.instanceColor)}return{update:Q,dispose:i}}var ih=new ZI,br=new KB(1,1),Eh=new Hi,oh=new $o,th=new Oi,Or=[],_r=[],Zr=new Float32Array(16),vr=new Float32Array(9),Pr=new Float32Array(4);function fQ(B,A,I){let g=B[0];if(g<=0||g>0)return B;let C=A*I,Q=Or[C];if(Q===void 0&&(Q=new Float32Array(C),Or[C]=Q),A!==0){g.toArray(Q,0);for(let i=1,E=0;i!==A;++i)E+=I,B[i].toArray(Q,E)}return Q}function PI(B,A){if(B.length!==A.length)return!1;for(let I=0,g=B.length;I<g;I++)if(B[I]!==A[I])return!1;return!0}function WI(B,A){for(let I=0,g=A.length;I<g;I++)B[I]=A[I]}function se(B,A){let I=_r[A];I===void 0&&(I=new Int32Array(A),_r[A]=I);for(let g=0;g!==A;++g)I[g]=B.allocateTextureUnit();return I}function Ay(B,A){let I=this.cache;I[0]!==A&&(B.uniform1f(this.addr,A),I[0]=A)}function Iy(B,A){let I=this.cache;if(A.x!==void 0)(I[0]!==A.x||I[1]!==A.y)&&(B.uniform2f(this.addr,A.x,A.y),I[0]=A.x,I[1]=A.y);else{if(PI(I,A))return;B.uniform2fv(this.addr,A),WI(I,A)}}function gy(B,A){let I=this.cache;if(A.x!==void 0)(I[0]!==A.x||I[1]!==A.y||I[2]!==A.z)&&(B.uniform3f(this.addr,A.x,A.y,A.z),I[0]=A.x,I[1]=A.y,I[2]=A.z);else if(A.r!==void 0)(I[0]!==A.r||I[1]!==A.g||I[2]!==A.b)&&(B.uniform3f(this.addr,A.r,A.g,A.b),I[0]=A.r,I[1]=A.g,I[2]=A.b);else{if(PI(I,A))return;B.uniform3fv(this.addr,A),WI(I,A)}}function Cy(B,A){let I=this.cache;if(A.x!==void 0)(I[0]!==A.x||I[1]!==A.y||I[2]!==A.z||I[3]!==A.w)&&(B.uniform4f(this.addr,A.x,A.y,A.z,A.w),I[0]=A.x,I[1]=A.y,I[2]=A.z,I[3]=A.w);else{if(PI(I,A))return;B.uniform4fv(this.addr,A),WI(I,A)}}function By(B,A){let I=this.cache,g=A.elements;if(g===void 0){if(PI(I,A))return;B.uniformMatrix2fv(this.addr,!1,A),WI(I,A)}else{if(PI(I,g))return;Pr.set(g),B.uniformMatrix2fv(this.addr,!1,Pr),WI(I,g)}}function Qy(B,A){let I=this.cache,g=A.elements;if(g===void 0){if(PI(I,A))return;B.uniformMatrix3fv(this.addr,!1,A),WI(I,A)}else{if(PI(I,g))return;vr.set(g),B.uniformMatrix3fv(this.addr,!1,vr),WI(I,g)}}function iy(B,A){let I=this.cache,g=A.elements;if(g===void 0){if(PI(I,A))return;B.uniformMatrix4fv(this.addr,!1,A),WI(I,A)}else{if(PI(I,g))return;Zr.set(g),B.uniformMatrix4fv(this.addr,!1,Zr),WI(I,g)}}function Ey(B,A){let I=this.cache;I[0]!==A&&(B.uniform1i(this.addr,A),I[0]=A)}function oy(B,A){let I=this.cache;if(A.x!==void 0)(I[0]!==A.x||I[1]!==A.y)&&(B.uniform2i(this.addr,A.x,A.y),I[0]=A.x,I[1]=A.y);else{if(PI(I,A))return;B.uniform2iv(this.addr,A),WI(I,A)}}function ty(B,A){let I=this.cache;if(A.x!==void 0)(I[0]!==A.x||I[1]!==A.y||I[2]!==A.z)&&(B.uniform3i(this.addr,A.x,A.y,A.z),I[0]=A.x,I[1]=A.y,I[2]=A.z);else{if(PI(I,A))return;B.uniform3iv(this.addr,A),WI(I,A)}}function ey(B,A){let I=this.cache;if(A.x!==void 0)(I[0]!==A.x||I[1]!==A.y||I[2]!==A.z||I[3]!==A.w)&&(B.uniform4i(this.addr,A.x,A.y,A.z,A.w),I[0]=A.x,I[1]=A.y,I[2]=A.z,I[3]=A.w);else{if(PI(I,A))return;B.uniform4iv(this.addr,A),WI(I,A)}}function sy(B,A){let I=this.cache;I[0]!==A&&(B.uniform1ui(this.addr,A),I[0]=A)}function ay(B,A){let I=this.cache;if(A.x!==void 0)(I[0]!==A.x||I[1]!==A.y)&&(B.uniform2ui(this.addr,A.x,A.y),I[0]=A.x,I[1]=A.y);else{if(PI(I,A))return;B.uniform2uiv(this.addr,A),WI(I,A)}}function ny(B,A){let I=this.cache;if(A.x!==void 0)(I[0]!==A.x||I[1]!==A.y||I[2]!==A.z)&&(B.uniform3ui(this.addr,A.x,A.y,A.z),I[0]=A.x,I[1]=A.y,I[2]=A.z);else{if(PI(I,A))return;B.uniform3uiv(this.addr,A),WI(I,A)}}function Dy(B,A){let I=this.cache;if(A.x!==void 0)(I[0]!==A.x||I[1]!==A.y||I[2]!==A.z||I[3]!==A.w)&&(B.uniform4ui(this.addr,A.x,A.y,A.z,A.w),I[0]=A.x,I[1]=A.y,I[2]=A.z,I[3]=A.w);else{if(PI(I,A))return;B.uniform4uiv(this.addr,A),WI(I,A)}}function ry(B,A,I){let g=this.cache,C=I.allocateTextureUnit();g[0]!==C&&(B.uniform1i(this.addr,C),g[0]=C);let Q;this.type===B.SAMPLER_2D_SHADOW?(br.compareFunction=Ia,Q=br):Q=ih,I.setTexture2D(A||Q,C)}function hy(B,A,I){let g=this.cache,C=I.allocateTextureUnit();g[0]!==C&&(B.uniform1i(this.addr,C),g[0]=C),I.setTexture3D(A||oh,C)}function cy(B,A,I){let g=this.cache,C=I.allocateTextureUnit();g[0]!==C&&(B.uniform1i(this.addr,C),g[0]=C),I.setTextureCube(A||th,C)}function wy(B,A,I){let g=this.cache,C=I.allocateTextureUnit();g[0]!==C&&(B.uniform1i(this.addr,C),g[0]=C),I.setTexture2DArray(A||Eh,C)}function Sy(B){switch(B){case 5126:return Ay;case 35664:return Iy;case 35665:return gy;case 35666:return Cy;case 35674:return By;case 35675:return Qy;case 35676:return iy;case 5124:case 35670:return Ey;case 35667:case 35671:return oy;case 35668:case 35672:return ty;case 35669:case 35673:return ey;case 5125:return sy;case 36294:return ay;case 36295:return ny;case 36296:return Dy;case 35678:case 36198:case 36298:case 36306:case 35682:return ry;case 35679:case 36299:case 36307:return hy;case 35680:case 36300:case 36308:case 36293:return cy;case 36289:case 36303:case 36311:case 36292:return wy}}function ly(B,A){B.uniform1fv(this.addr,A)}function yy(B,A){let I=fQ(A,this.size,2);B.uniform2fv(this.addr,I)}function Gy(B,A){let I=fQ(A,this.size,3);B.uniform3fv(this.addr,I)}function ky(B,A){let I=fQ(A,this.size,4);B.uniform4fv(this.addr,I)}function My(B,A){let I=fQ(A,this.size,4);B.uniformMatrix2fv(this.addr,!1,I)}function Ky(B,A){let I=fQ(A,this.size,9);B.uniformMatrix3fv(this.addr,!1,I)}function Uy(B,A){let I=fQ(A,this.size,16);B.uniformMatrix4fv(this.addr,!1,I)}function Ny(B,A){B.uniform1iv(this.addr,A)}function Fy(B,A){B.uniform2iv(this.addr,A)}function Jy(B,A){B.uniform3iv(this.addr,A)}function py(B,A){B.uniform4iv(this.addr,A)}function Ry(B,A){B.uniform1uiv(this.addr,A)}function dy(B,A){B.uniform2uiv(this.addr,A)}function uy(B,A){B.uniform3uiv(this.addr,A)}function fy(B,A){B.uniform4uiv(this.addr,A)}function Yy(B,A,I){let g=this.cache,C=A.length,Q=se(I,C);PI(g,Q)||(B.uniform1iv(this.addr,Q),WI(g,Q));for(let i=0;i!==C;++i)I.setTexture2D(A[i]||ih,Q[i])}function qy(B,A,I){let g=this.cache,C=A.length,Q=se(I,C);PI(g,Q)||(B.uniform1iv(this.addr,Q),WI(g,Q));for(let i=0;i!==C;++i)I.setTexture3D(A[i]||oh,Q[i])}function Ly(B,A,I){let g=this.cache,C=A.length,Q=se(I,C);PI(g,Q)||(B.uniform1iv(this.addr,Q),WI(g,Q));for(let i=0;i!==C;++i)I.setTextureCube(A[i]||th,Q[i])}function my(B,A,I){let g=this.cache,C=A.length,Q=se(I,C);PI(g,Q)||(B.uniform1iv(this.addr,Q),WI(g,Q));for(let i=0;i!==C;++i)I.setTexture2DArray(A[i]||Eh,Q[i])}function Hy(B){switch(B){case 5126:return ly;case 35664:return yy;case 35665:return Gy;case 35666:return ky;case 35674:return My;case 35675:return Ky;case 35676:return Uy;case 5124:case 35670:return Ny;case 35667:case 35671:return Fy;case 35668:case 35672:return Jy;case 35669:case 35673:return py;case 5125:return Ry;case 36294:return dy;case 36295:return uy;case 36296:return fy;case 35678:case 36198:case 36298:case 36306:case 35682:return Yy;case 35679:case 36299:case 36307:return qy;case 35680:case 36300:case 36308:case 36293:return Ly;case 36289:case 36303:case 36311:case 36292:return my}}var ra=class{constructor(A,I,g){this.id=A,this.addr=g,this.cache=[],this.type=I.type,this.setValue=Sy(I.type)}},ha=class{constructor(A,I,g){this.id=A,this.addr=g,this.cache=[],this.type=I.type,this.size=I.size,this.setValue=Hy(I.type)}},ca=class{constructor(A){this.id=A,this.seq=[],this.map={}}setValue(A,I,g){let C=this.seq;for(let Q=0,i=C.length;Q!==i;++Q){let E=C[Q];E.setValue(A,I[E.id],g)}}},Da=/(\w+)(\])?(\[|\.)?/g;function Wr(B,A){B.seq.push(A),B.map[A.id]=A}function Ty(B,A,I){let g=B.name,C=g.length;for(Da.lastIndex=0;;){let Q=Da.exec(g),i=Da.lastIndex,E=Q[1],o=Q[2]==="]",t=Q[3];if(o&&(E=E|0),t===void 0||t==="["&&i+2===C){Wr(I,t===void 0?new ra(E,B,A):new ha(E,B,A));break}else{let s=I.map[E];s===void 0&&(s=new ca(E),Wr(I,s)),I=s}}}var uQ=class{constructor(A,I){this.seq=[],this.map={};let g=A.getProgramParameter(I,A.ACTIVE_UNIFORMS);for(let C=0;C<g;++C){let Q=A.getActiveUniform(I,C),i=A.getUniformLocation(I,Q.name);Ty(Q,i,this)}}setValue(A,I,g,C){let Q=this.map[I];Q!==void 0&&Q.setValue(A,g,C)}setOptional(A,I,g){let C=I[g];C!==void 0&&this.setValue(A,g,C)}static upload(A,I,g,C){for(let Q=0,i=I.length;Q!==i;++Q){let E=I[Q],o=g[E.id];o.needsUpdate!==!1&&E.setValue(A,o.value,C)}}static seqWithValue(A,I){let g=[];for(let C=0,Q=A.length;C!==Q;++C){let i=A[C];i.id in I&&g.push(i)}return g}};function jr(B,A,I){let g=B.createShader(A);return B.shaderSource(g,I),B.compileShader(g),g}var xy=37297,by=0;function Oy(B,A){let I=B.split(`
`),g=[],C=Math.max(A-6,0),Q=Math.min(A+6,I.length);for(let i=C;i<Q;i++){let E=i+1;g.push(`${E===A?">":" "} ${E}: ${I[i]}`)}return g.join(`
`)}var Vr=new _A;function _y(B){QI._getMatrix(Vr,QI.workingColorSpace,B);let A=`mat3( ${Vr.elements.map(I=>I.toFixed(4))} )`;switch(QI.getTransfer(B)){case Li:return[A,"LinearTransferOETF"];case rI:return[A,"sRGBTransferOETF"];default:return console.warn("THREE.WebGLProgram: Unsupported color space: ",B),[A,"LinearTransferOETF"]}}function Xr(B,A,I){let g=B.getShaderParameter(A,B.COMPILE_STATUS),Q=(B.getShaderInfoLog(A)||"").trim();if(g&&Q==="")return"";let i=/ERROR: 0:(\d+)/.exec(Q);if(i){let E=parseInt(i[1]);return I.toUpperCase()+`

`+Q+`

`+Oy(B.getShaderSource(A),E)}else return Q}function Zy(B,A){let I=_y(A);return[`vec4 ${B}( vec4 value ) {`,`	return ${I[1]}( vec4( value.rgb * ${I[0]}, value.a ) );`,"}"].join(`
`)}function vy(B,A){let I;switch(A){case or:I="Linear";break;case tr:I="Reinhard";break;case er:I="Cineon";break;case sr:I="ACESFilmic";break;case nr:I="AgX";break;case Dr:I="Neutral";break;case ar:I="Custom";break;default:console.warn("THREE.WebGLProgram: Unsupported toneMapping:",A),I="Linear"}return"vec3 "+B+"( vec3 color ) { return "+I+"ToneMapping( color ); }"}var oe=new f;function Py(){QI.getLuminanceCoefficients(oe);let B=oe.x.toFixed(4),A=oe.y.toFixed(4),I=oe.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${B}, ${A}, ${I} );`,"	return dot( weights, rgb );","}"].join(`
`)}function Wy(B){return[B.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",B.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(cE).join(`
`)}function jy(B){let A=[];for(let I in B){let g=B[I];g!==!1&&A.push("#define "+I+" "+g)}return A.join(`
`)}function Vy(B,A){let I={},g=B.getProgramParameter(A,B.ACTIVE_ATTRIBUTES);for(let C=0;C<g;C++){let Q=B.getActiveAttrib(A,C),i=Q.name,E=1;Q.type===B.FLOAT_MAT2&&(E=2),Q.type===B.FLOAT_MAT3&&(E=3),Q.type===B.FLOAT_MAT4&&(E=4),I[i]={type:Q.type,location:B.getAttribLocation(A,i),locationSize:E}}return I}function cE(B){return B!==""}function zr(B,A){let I=A.numSpotLightShadows+A.numSpotLightMaps-A.numSpotLightShadowsWithMaps;return B.replace(/NUM_DIR_LIGHTS/g,A.numDirLights).replace(/NUM_SPOT_LIGHTS/g,A.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,A.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,I).replace(/NUM_RECT_AREA_LIGHTS/g,A.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,A.numPointLights).replace(/NUM_HEMI_LIGHTS/g,A.numHemiLights).replace(/NUM_DIR_LIGHT_SHADOWS/g,A.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,A.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,A.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,A.numPointLightShadows)}function $r(B,A){return B.replace(/NUM_CLIPPING_PLANES/g,A.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,A.numClippingPlanes-A.numClipIntersection)}var Xy=/^[ \t]*#include +<([\w\d./]+)>/gm;function wa(B){return B.replace(Xy,$y)}var zy=new Map;function $y(B,A){let I=VA[A];if(I===void 0){let g=zy.get(A);if(g!==void 0)I=VA[g],console.warn('THREE.WebGLRenderer: Shader chunk "%s" has been deprecated. Use "%s" instead.',A,g);else throw new Error("Can not resolve #include <"+A+">")}return wa(I)}var AG=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function Ah(B){return B.replace(AG,IG)}function IG(B,A,I,g){let C="";for(let Q=parseInt(A);Q<parseInt(I);Q++)C+=g.replace(/\[\s*i\s*\]/g,"[ "+Q+" ]").replace(/UNROLLED_LOOP_INDEX/g,Q);return C}function Ih(B){let A=`precision ${B.precision} float;
	precision ${B.precision} int;
	precision ${B.precision} sampler2D;
	precision ${B.precision} samplerCube;
	precision ${B.precision} sampler3D;
	precision ${B.precision} sampler2DArray;
	precision ${B.precision} sampler2DShadow;
	precision ${B.precision} samplerCubeShadow;
	precision ${B.precision} sampler2DArrayShadow;
	precision ${B.precision} isampler2D;
	precision ${B.precision} isampler3D;
	precision ${B.precision} isamplerCube;
	precision ${B.precision} isampler2DArray;
	precision ${B.precision} usampler2D;
	precision ${B.precision} usampler3D;
	precision ${B.precision} usamplerCube;
	precision ${B.precision} usampler2DArray;
	`;return B.precision==="highp"?A+=`
#define HIGH_PRECISION`:B.precision==="mediump"?A+=`
#define MEDIUM_PRECISION`:B.precision==="lowp"&&(A+=`
#define LOW_PRECISION`),A}function gG(B){let A="SHADOWMAP_TYPE_BASIC";return B.shadowMapType===eE?A="SHADOWMAP_TYPE_PCF":B.shadowMapType===xD?A="SHADOWMAP_TYPE_PCF_SOFT":B.shadowMapType===tC&&(A="SHADOWMAP_TYPE_VSM"),A}function CG(B){let A="ENVMAP_TYPE_CUBE";if(B.envMap)switch(B.envMapMode){case FB:case JB:A="ENVMAP_TYPE_CUBE";break;case sE:A="ENVMAP_TYPE_CUBE_UV";break}return A}function BG(B){let A="ENVMAP_MODE_REFLECTION";if(B.envMap)switch(B.envMapMode){case JB:A="ENVMAP_MODE_REFRACTION";break}return A}function QG(B){let A="ENVMAP_BLENDING_NONE";if(B.envMap)switch(B.combine){case _s:A="ENVMAP_BLENDING_MULTIPLY";break;case ir:A="ENVMAP_BLENDING_MIX";break;case Er:A="ENVMAP_BLENDING_ADD";break}return A}function iG(B){let A=B.envMapCubeUVHeight;if(A===null)return null;let I=Math.log2(A)-2,g=1/A;return{texelWidth:1/(3*Math.max(Math.pow(2,I),112)),texelHeight:g,maxMip:I}}function EG(B,A,I,g){let C=B.getContext(),Q=I.defines,i=I.vertexShader,E=I.fragmentShader,o=gG(I),t=CG(I),e=BG(I),s=QG(I),a=iG(I),n=Wy(I),c=jy(Q),w=C.createProgram(),h,r,k=I.glslVersion?"#version "+I.glslVersion+`
`:"";I.isRawShaderMaterial?(h=["#define SHADER_TYPE "+I.shaderType,"#define SHADER_NAME "+I.shaderName,c].filter(cE).join(`
`),h.length>0&&(h+=`
`),r=["#define SHADER_TYPE "+I.shaderType,"#define SHADER_NAME "+I.shaderName,c].filter(cE).join(`
`),r.length>0&&(r+=`
`)):(h=[Ih(I),"#define SHADER_TYPE "+I.shaderType,"#define SHADER_NAME "+I.shaderName,c,I.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",I.batching?"#define USE_BATCHING":"",I.batchingColor?"#define USE_BATCHING_COLOR":"",I.instancing?"#define USE_INSTANCING":"",I.instancingColor?"#define USE_INSTANCING_COLOR":"",I.instancingMorph?"#define USE_INSTANCING_MORPH":"",I.useFog&&I.fog?"#define USE_FOG":"",I.useFog&&I.fogExp2?"#define FOG_EXP2":"",I.map?"#define USE_MAP":"",I.envMap?"#define USE_ENVMAP":"",I.envMap?"#define "+e:"",I.lightMap?"#define USE_LIGHTMAP":"",I.aoMap?"#define USE_AOMAP":"",I.bumpMap?"#define USE_BUMPMAP":"",I.normalMap?"#define USE_NORMALMAP":"",I.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",I.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",I.displacementMap?"#define USE_DISPLACEMENTMAP":"",I.emissiveMap?"#define USE_EMISSIVEMAP":"",I.anisotropy?"#define USE_ANISOTROPY":"",I.anisotropyMap?"#define USE_ANISOTROPYMAP":"",I.clearcoatMap?"#define USE_CLEARCOATMAP":"",I.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",I.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",I.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",I.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",I.specularMap?"#define USE_SPECULARMAP":"",I.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",I.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",I.roughnessMap?"#define USE_ROUGHNESSMAP":"",I.metalnessMap?"#define USE_METALNESSMAP":"",I.alphaMap?"#define USE_ALPHAMAP":"",I.alphaHash?"#define USE_ALPHAHASH":"",I.transmission?"#define USE_TRANSMISSION":"",I.transmissionMap?"#define USE_TRANSMISSIONMAP":"",I.thicknessMap?"#define USE_THICKNESSMAP":"",I.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",I.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",I.mapUv?"#define MAP_UV "+I.mapUv:"",I.alphaMapUv?"#define ALPHAMAP_UV "+I.alphaMapUv:"",I.lightMapUv?"#define LIGHTMAP_UV "+I.lightMapUv:"",I.aoMapUv?"#define AOMAP_UV "+I.aoMapUv:"",I.emissiveMapUv?"#define EMISSIVEMAP_UV "+I.emissiveMapUv:"",I.bumpMapUv?"#define BUMPMAP_UV "+I.bumpMapUv:"",I.normalMapUv?"#define NORMALMAP_UV "+I.normalMapUv:"",I.displacementMapUv?"#define DISPLACEMENTMAP_UV "+I.displacementMapUv:"",I.metalnessMapUv?"#define METALNESSMAP_UV "+I.metalnessMapUv:"",I.roughnessMapUv?"#define ROUGHNESSMAP_UV "+I.roughnessMapUv:"",I.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+I.anisotropyMapUv:"",I.clearcoatMapUv?"#define CLEARCOATMAP_UV "+I.clearcoatMapUv:"",I.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+I.clearcoatNormalMapUv:"",I.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+I.clearcoatRoughnessMapUv:"",I.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+I.iridescenceMapUv:"",I.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+I.iridescenceThicknessMapUv:"",I.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+I.sheenColorMapUv:"",I.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+I.sheenRoughnessMapUv:"",I.specularMapUv?"#define SPECULARMAP_UV "+I.specularMapUv:"",I.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+I.specularColorMapUv:"",I.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+I.specularIntensityMapUv:"",I.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+I.transmissionMapUv:"",I.thicknessMapUv?"#define THICKNESSMAP_UV "+I.thicknessMapUv:"",I.vertexTangents&&I.flatShading===!1?"#define USE_TANGENT":"",I.vertexColors?"#define USE_COLOR":"",I.vertexAlphas?"#define USE_COLOR_ALPHA":"",I.vertexUv1s?"#define USE_UV1":"",I.vertexUv2s?"#define USE_UV2":"",I.vertexUv3s?"#define USE_UV3":"",I.pointsUvs?"#define USE_POINTS_UV":"",I.flatShading?"#define FLAT_SHADED":"",I.skinning?"#define USE_SKINNING":"",I.morphTargets?"#define USE_MORPHTARGETS":"",I.morphNormals&&I.flatShading===!1?"#define USE_MORPHNORMALS":"",I.morphColors?"#define USE_MORPHCOLORS":"",I.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+I.morphTextureStride:"",I.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+I.morphTargetsCount:"",I.doubleSided?"#define DOUBLE_SIDED":"",I.flipSided?"#define FLIP_SIDED":"",I.shadowMapEnabled?"#define USE_SHADOWMAP":"",I.shadowMapEnabled?"#define "+o:"",I.sizeAttenuation?"#define USE_SIZEATTENUATION":"",I.numLightProbes>0?"#define USE_LIGHT_PROBES":"",I.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",I.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(cE).join(`
`),r=[Ih(I),"#define SHADER_TYPE "+I.shaderType,"#define SHADER_NAME "+I.shaderName,c,I.useFog&&I.fog?"#define USE_FOG":"",I.useFog&&I.fogExp2?"#define FOG_EXP2":"",I.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",I.map?"#define USE_MAP":"",I.matcap?"#define USE_MATCAP":"",I.envMap?"#define USE_ENVMAP":"",I.envMap?"#define "+t:"",I.envMap?"#define "+e:"",I.envMap?"#define "+s:"",a?"#define CUBEUV_TEXEL_WIDTH "+a.texelWidth:"",a?"#define CUBEUV_TEXEL_HEIGHT "+a.texelHeight:"",a?"#define CUBEUV_MAX_MIP "+a.maxMip+".0":"",I.lightMap?"#define USE_LIGHTMAP":"",I.aoMap?"#define USE_AOMAP":"",I.bumpMap?"#define USE_BUMPMAP":"",I.normalMap?"#define USE_NORMALMAP":"",I.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",I.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",I.emissiveMap?"#define USE_EMISSIVEMAP":"",I.anisotropy?"#define USE_ANISOTROPY":"",I.anisotropyMap?"#define USE_ANISOTROPYMAP":"",I.clearcoat?"#define USE_CLEARCOAT":"",I.clearcoatMap?"#define USE_CLEARCOATMAP":"",I.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",I.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",I.dispersion?"#define USE_DISPERSION":"",I.iridescence?"#define USE_IRIDESCENCE":"",I.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",I.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",I.specularMap?"#define USE_SPECULARMAP":"",I.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",I.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",I.roughnessMap?"#define USE_ROUGHNESSMAP":"",I.metalnessMap?"#define USE_METALNESSMAP":"",I.alphaMap?"#define USE_ALPHAMAP":"",I.alphaTest?"#define USE_ALPHATEST":"",I.alphaHash?"#define USE_ALPHAHASH":"",I.sheen?"#define USE_SHEEN":"",I.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",I.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",I.transmission?"#define USE_TRANSMISSION":"",I.transmissionMap?"#define USE_TRANSMISSIONMAP":"",I.thicknessMap?"#define USE_THICKNESSMAP":"",I.vertexTangents&&I.flatShading===!1?"#define USE_TANGENT":"",I.vertexColors||I.instancingColor||I.batchingColor?"#define USE_COLOR":"",I.vertexAlphas?"#define USE_COLOR_ALPHA":"",I.vertexUv1s?"#define USE_UV1":"",I.vertexUv2s?"#define USE_UV2":"",I.vertexUv3s?"#define USE_UV3":"",I.pointsUvs?"#define USE_POINTS_UV":"",I.gradientMap?"#define USE_GRADIENTMAP":"",I.flatShading?"#define FLAT_SHADED":"",I.doubleSided?"#define DOUBLE_SIDED":"",I.flipSided?"#define FLIP_SIDED":"",I.shadowMapEnabled?"#define USE_SHADOWMAP":"",I.shadowMapEnabled?"#define "+o:"",I.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",I.numLightProbes>0?"#define USE_LIGHT_PROBES":"",I.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",I.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",I.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",I.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",I.toneMapping!==qC?"#define TONE_MAPPING":"",I.toneMapping!==qC?VA.tonemapping_pars_fragment:"",I.toneMapping!==qC?vy("toneMapping",I.toneMapping):"",I.dithering?"#define DITHERING":"",I.opaque?"#define OPAQUE":"",VA.colorspace_pars_fragment,Zy("linearToOutputTexel",I.outputColorSpace),Py(),I.useDepthPacking?"#define DEPTH_PACKING "+I.depthPacking:"",`
`].filter(cE).join(`
`)),i=wa(i),i=zr(i,I),i=$r(i,I),E=wa(E),E=zr(E,I),E=$r(E,I),i=Ah(i),E=Ah(E),I.isRawShaderMaterial!==!0&&(k=`#version 300 es
`,h=[n,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+h,r=["#define varying in",I.glslVersion===ga?"":"layout(location = 0) out highp vec4 pc_fragColor;",I.glslVersion===ga?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+r);let l=k+h+i,S=k+r+E,U=jr(C,C.VERTEX_SHADER,l),N=jr(C,C.FRAGMENT_SHADER,S);C.attachShader(w,U),C.attachShader(w,N),I.index0AttributeName!==void 0?C.bindAttribLocation(w,0,I.index0AttributeName):I.morphTargets===!0&&C.bindAttribLocation(w,0,"position"),C.linkProgram(w);function p(u){if(B.debug.checkShaderErrors){let m=C.getProgramInfoLog(w)||"",O=C.getShaderInfoLog(U)||"",v=C.getShaderInfoLog(N)||"",X=m.trim(),j=O.trim(),iA=v.trim(),P=!0,eA=!0;if(C.getProgramParameter(w,C.LINK_STATUS)===!1)if(P=!1,typeof B.debug.onShaderError=="function")B.debug.onShaderError(C,w,U,N);else{let wA=Xr(C,U,"vertex"),FA=Xr(C,N,"fragment");console.error("THREE.WebGLProgram: Shader Error "+C.getError()+" - VALIDATE_STATUS "+C.getProgramParameter(w,C.VALIDATE_STATUS)+`

Material Name: `+u.name+`
Material Type: `+u.type+`

Program Info Log: `+X+`
`+wA+`
`+FA)}else X!==""?console.warn("THREE.WebGLProgram: Program Info Log:",X):(j===""||iA==="")&&(eA=!1);eA&&(u.diagnostics={runnable:P,programLog:X,vertexShader:{log:j,prefix:h},fragmentShader:{log:iA,prefix:r}})}C.deleteShader(U),C.deleteShader(N),d=new uQ(C,w),M=Vy(C,w)}let d;this.getUniforms=function(){return d===void 0&&p(this),d};let M;this.getAttributes=function(){return M===void 0&&p(this),M};let G=I.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return G===!1&&(G=C.getProgramParameter(w,xy)),G},this.destroy=function(){g.releaseStatesOfProgram(this),C.deleteProgram(w),this.program=void 0},this.type=I.shaderType,this.name=I.shaderName,this.id=by++,this.cacheKey=A,this.usedTimes=1,this.program=w,this.vertexShader=U,this.fragmentShader=N,this}var oG=0,Sa=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(A){let I=A.vertexShader,g=A.fragmentShader,C=this._getShaderStage(I),Q=this._getShaderStage(g),i=this._getShaderCacheForMaterial(A);return i.has(C)===!1&&(i.add(C),C.usedTimes++),i.has(Q)===!1&&(i.add(Q),Q.usedTimes++),this}remove(A){let I=this.materialCache.get(A);for(let g of I)g.usedTimes--,g.usedTimes===0&&this.shaderCache.delete(g.code);return this.materialCache.delete(A),this}getVertexShaderID(A){return this._getShaderStage(A.vertexShader).id}getFragmentShaderID(A){return this._getShaderStage(A.fragmentShader).id}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(A){let I=this.materialCache,g=I.get(A);return g===void 0&&(g=new Set,I.set(A,g)),g}_getShaderStage(A){let I=this.shaderCache,g=I.get(A);return g===void 0&&(g=new la(A),I.set(A,g)),g}},la=class{constructor(A){this.id=oG++,this.code=A,this.usedTimes=0}};function tG(B,A,I,g,C,Q,i){let E=new Ti,o=new Sa,t=new Set,e=[],s=C.logarithmicDepthBuffer,a=C.vertexTextures,n=C.precision,c={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distanceRGBA",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function w(M){return t.add(M),M===0?"uv":`uv${M}`}function h(M,G,u,m,O){let v=m.fog,X=O.geometry,j=M.isMeshStandardMaterial?m.environment:null,iA=(M.isMeshStandardMaterial?I:A).get(M.envMap||j),P=iA&&iA.mapping===sE?iA.image.height:null,eA=c[M.type];M.precision!==null&&(n=C.getMaxPrecision(M.precision),n!==M.precision&&console.warn("THREE.WebGLProgram.getParameters:",M.precision,"not supported, using",n,"instead."));let wA=X.morphAttributes.position||X.morphAttributes.normal||X.morphAttributes.color,FA=wA!==void 0?wA.length:0,XA=0;X.morphAttributes.position!==void 0&&(XA=1),X.morphAttributes.normal!==void 0&&(XA=2),X.morphAttributes.color!==void 0&&(XA=3);let hA,JA,MA,b;if(eA){let sI=sC[eA];hA=sI.vertexShader,JA=sI.fragmentShader}else hA=M.vertexShader,JA=M.fragmentShader,o.update(M),MA=o.getVertexShaderID(M),b=o.getFragmentShaderID(M);let W=B.getRenderTarget(),IA=B.state.buffers.depth.getReversed(),sA=O.isInstancedMesh===!0,oA=O.isBatchedMesh===!0,LA=!!M.map,nI=!!M.matcap,R=!!iA,$A=!!M.aoMap,TA=!!M.lightMap,pA=!!M.bumpMap,DA=!!M.normalMap,NI=!!M.displacementMap,kA=!!M.emissiveMap,jA=!!M.metalnessMap,jI=!!M.roughnessMap,qI=M.anisotropy>0,F=M.clearcoat>0,y=M.dispersion>0,x=M.iridescence>0,z=M.sheen>0,AA=M.transmission>0,V=qI&&!!M.anisotropyMap,RA=F&&!!M.clearcoatMap,EA=F&&!!M.clearcoatNormalMap,KA=F&&!!M.clearcoatRoughnessMap,UA=x&&!!M.iridescenceMap,BA=x&&!!M.iridescenceThicknessMap,cA=z&&!!M.sheenColorMap,HA=z&&!!M.sheenRoughnessMap,NA=!!M.specularMap,nA=!!M.specularColorMap,PA=!!M.specularIntensityMap,q=AA&&!!M.transmissionMap,QA=AA&&!!M.thicknessMap,tA=!!M.gradientMap,lA=!!M.alphaMap,gA=M.alphaTest>0,$=!!M.alphaHash,GA=!!M.extensions,OA=qC;M.toneMapped&&(W===null||W.isXRRenderTarget===!0)&&(OA=B.toneMapping);let GI={shaderID:eA,shaderType:M.type,shaderName:M.name,vertexShader:hA,fragmentShader:JA,defines:M.defines,customVertexShaderID:MA,customFragmentShaderID:b,isRawShaderMaterial:M.isRawShaderMaterial===!0,glslVersion:M.glslVersion,precision:n,batching:oA,batchingColor:oA&&O._colorsTexture!==null,instancing:sA,instancingColor:sA&&O.instanceColor!==null,instancingMorph:sA&&O.morphTexture!==null,supportsVertexTextures:a,outputColorSpace:W===null?B.outputColorSpace:W.isXRRenderTarget===!0?W.texture.colorSpace:Cg,alphaToCoverage:!!M.alphaToCoverage,map:LA,matcap:nI,envMap:R,envMapMode:R&&iA.mapping,envMapCubeUVHeight:P,aoMap:$A,lightMap:TA,bumpMap:pA,normalMap:DA,displacementMap:a&&NI,emissiveMap:kA,normalMapObjectSpace:DA&&M.normalMapType===Gr,normalMapTangentSpace:DA&&M.normalMapType===Aa,metalnessMap:jA,roughnessMap:jI,anisotropy:qI,anisotropyMap:V,clearcoat:F,clearcoatMap:RA,clearcoatNormalMap:EA,clearcoatRoughnessMap:KA,dispersion:y,iridescence:x,iridescenceMap:UA,iridescenceThicknessMap:BA,sheen:z,sheenColorMap:cA,sheenRoughnessMap:HA,specularMap:NA,specularColorMap:nA,specularIntensityMap:PA,transmission:AA,transmissionMap:q,thicknessMap:QA,gradientMap:tA,opaque:M.transparent===!1&&M.blending===hB&&M.alphaToCoverage===!1,alphaMap:lA,alphaTest:gA,alphaHash:$,combine:M.combine,mapUv:LA&&w(M.map.channel),aoMapUv:$A&&w(M.aoMap.channel),lightMapUv:TA&&w(M.lightMap.channel),bumpMapUv:pA&&w(M.bumpMap.channel),normalMapUv:DA&&w(M.normalMap.channel),displacementMapUv:NI&&w(M.displacementMap.channel),emissiveMapUv:kA&&w(M.emissiveMap.channel),metalnessMapUv:jA&&w(M.metalnessMap.channel),roughnessMapUv:jI&&w(M.roughnessMap.channel),anisotropyMapUv:V&&w(M.anisotropyMap.channel),clearcoatMapUv:RA&&w(M.clearcoatMap.channel),clearcoatNormalMapUv:EA&&w(M.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:KA&&w(M.clearcoatRoughnessMap.channel),iridescenceMapUv:UA&&w(M.iridescenceMap.channel),iridescenceThicknessMapUv:BA&&w(M.iridescenceThicknessMap.channel),sheenColorMapUv:cA&&w(M.sheenColorMap.channel),sheenRoughnessMapUv:HA&&w(M.sheenRoughnessMap.channel),specularMapUv:NA&&w(M.specularMap.channel),specularColorMapUv:nA&&w(M.specularColorMap.channel),specularIntensityMapUv:PA&&w(M.specularIntensityMap.channel),transmissionMapUv:q&&w(M.transmissionMap.channel),thicknessMapUv:QA&&w(M.thicknessMap.channel),alphaMapUv:lA&&w(M.alphaMap.channel),vertexTangents:!!X.attributes.tangent&&(DA||qI),vertexColors:M.vertexColors,vertexAlphas:M.vertexColors===!0&&!!X.attributes.color&&X.attributes.color.itemSize===4,pointsUvs:O.isPoints===!0&&!!X.attributes.uv&&(LA||lA),fog:!!v,useFog:M.fog===!0,fogExp2:!!v&&v.isFogExp2,flatShading:M.flatShading===!0&&M.wireframe===!1,sizeAttenuation:M.sizeAttenuation===!0,logarithmicDepthBuffer:s,reversedDepthBuffer:IA,skinning:O.isSkinnedMesh===!0,morphTargets:X.morphAttributes.position!==void 0,morphNormals:X.morphAttributes.normal!==void 0,morphColors:X.morphAttributes.color!==void 0,morphTargetsCount:FA,morphTextureStride:XA,numDirLights:G.directional.length,numPointLights:G.point.length,numSpotLights:G.spot.length,numSpotLightMaps:G.spotLightMap.length,numRectAreaLights:G.rectArea.length,numHemiLights:G.hemi.length,numDirLightShadows:G.directionalShadowMap.length,numPointLightShadows:G.pointShadowMap.length,numSpotLightShadows:G.spotShadowMap.length,numSpotLightShadowsWithMaps:G.numSpotLightShadowsWithMaps,numLightProbes:G.numLightProbes,numClippingPlanes:i.numPlanes,numClipIntersection:i.numIntersection,dithering:M.dithering,shadowMapEnabled:B.shadowMap.enabled&&u.length>0,shadowMapType:B.shadowMap.type,toneMapping:OA,decodeVideoTexture:LA&&M.map.isVideoTexture===!0&&QI.getTransfer(M.map.colorSpace)===rI,decodeVideoTextureEmissive:kA&&M.emissiveMap.isVideoTexture===!0&&QI.getTransfer(M.emissiveMap.colorSpace)===rI,premultipliedAlpha:M.premultipliedAlpha,doubleSided:M.side===Yg,flipSided:M.side===ag,useDepthPacking:M.depthPacking>=0,depthPacking:M.depthPacking||0,index0AttributeName:M.index0AttributeName,extensionClipCullDistance:GA&&M.extensions.clipCullDistance===!0&&g.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(GA&&M.extensions.multiDraw===!0||oA)&&g.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:g.has("KHR_parallel_shader_compile"),customProgramCacheKey:M.customProgramCacheKey()};return GI.vertexUv1s=t.has(1),GI.vertexUv2s=t.has(2),GI.vertexUv3s=t.has(3),t.clear(),GI}function r(M){let G=[];if(M.shaderID?G.push(M.shaderID):(G.push(M.customVertexShaderID),G.push(M.customFragmentShaderID)),M.defines!==void 0)for(let u in M.defines)G.push(u),G.push(M.defines[u]);return M.isRawShaderMaterial===!1&&(k(G,M),l(G,M),G.push(B.outputColorSpace)),G.push(M.customProgramCacheKey),G.join()}function k(M,G){M.push(G.precision),M.push(G.outputColorSpace),M.push(G.envMapMode),M.push(G.envMapCubeUVHeight),M.push(G.mapUv),M.push(G.alphaMapUv),M.push(G.lightMapUv),M.push(G.aoMapUv),M.push(G.bumpMapUv),M.push(G.normalMapUv),M.push(G.displacementMapUv),M.push(G.emissiveMapUv),M.push(G.metalnessMapUv),M.push(G.roughnessMapUv),M.push(G.anisotropyMapUv),M.push(G.clearcoatMapUv),M.push(G.clearcoatNormalMapUv),M.push(G.clearcoatRoughnessMapUv),M.push(G.iridescenceMapUv),M.push(G.iridescenceThicknessMapUv),M.push(G.sheenColorMapUv),M.push(G.sheenRoughnessMapUv),M.push(G.specularMapUv),M.push(G.specularColorMapUv),M.push(G.specularIntensityMapUv),M.push(G.transmissionMapUv),M.push(G.thicknessMapUv),M.push(G.combine),M.push(G.fogExp2),M.push(G.sizeAttenuation),M.push(G.morphTargetsCount),M.push(G.morphAttributeCount),M.push(G.numDirLights),M.push(G.numPointLights),M.push(G.numSpotLights),M.push(G.numSpotLightMaps),M.push(G.numHemiLights),M.push(G.numRectAreaLights),M.push(G.numDirLightShadows),M.push(G.numPointLightShadows),M.push(G.numSpotLightShadows),M.push(G.numSpotLightShadowsWithMaps),M.push(G.numLightProbes),M.push(G.shadowMapType),M.push(G.toneMapping),M.push(G.numClippingPlanes),M.push(G.numClipIntersection),M.push(G.depthPacking)}function l(M,G){E.disableAll(),G.supportsVertexTextures&&E.enable(0),G.instancing&&E.enable(1),G.instancingColor&&E.enable(2),G.instancingMorph&&E.enable(3),G.matcap&&E.enable(4),G.envMap&&E.enable(5),G.normalMapObjectSpace&&E.enable(6),G.normalMapTangentSpace&&E.enable(7),G.clearcoat&&E.enable(8),G.iridescence&&E.enable(9),G.alphaTest&&E.enable(10),G.vertexColors&&E.enable(11),G.vertexAlphas&&E.enable(12),G.vertexUv1s&&E.enable(13),G.vertexUv2s&&E.enable(14),G.vertexUv3s&&E.enable(15),G.vertexTangents&&E.enable(16),G.anisotropy&&E.enable(17),G.alphaHash&&E.enable(18),G.batching&&E.enable(19),G.dispersion&&E.enable(20),G.batchingColor&&E.enable(21),G.gradientMap&&E.enable(22),M.push(E.mask),E.disableAll(),G.fog&&E.enable(0),G.useFog&&E.enable(1),G.flatShading&&E.enable(2),G.logarithmicDepthBuffer&&E.enable(3),G.reversedDepthBuffer&&E.enable(4),G.skinning&&E.enable(5),G.morphTargets&&E.enable(6),G.morphNormals&&E.enable(7),G.morphColors&&E.enable(8),G.premultipliedAlpha&&E.enable(9),G.shadowMapEnabled&&E.enable(10),G.doubleSided&&E.enable(11),G.flipSided&&E.enable(12),G.useDepthPacking&&E.enable(13),G.dithering&&E.enable(14),G.transmission&&E.enable(15),G.sheen&&E.enable(16),G.opaque&&E.enable(17),G.pointsUvs&&E.enable(18),G.decodeVideoTexture&&E.enable(19),G.decodeVideoTextureEmissive&&E.enable(20),G.alphaToCoverage&&E.enable(21),M.push(E.mask)}function S(M){let G=c[M.type],u;if(G){let m=sC[G];u=ur.clone(m.uniforms)}else u=M.uniforms;return u}function U(M,G){let u;for(let m=0,O=e.length;m<O;m++){let v=e[m];if(v.cacheKey===G){u=v,++u.usedTimes;break}}return u===void 0&&(u=new EG(B,G,M,Q),e.push(u)),u}function N(M){if(--M.usedTimes===0){let G=e.indexOf(M);e[G]=e[e.length-1],e.pop(),M.destroy()}}function p(M){o.remove(M)}function d(){o.dispose()}return{getParameters:h,getProgramCacheKey:r,getUniforms:S,acquireProgram:U,releaseProgram:N,releaseShaderCache:p,programs:e,dispose:d}}function eG(){let B=new WeakMap;function A(i){return B.has(i)}function I(i){let E=B.get(i);return E===void 0&&(E={},B.set(i,E)),E}function g(i){B.delete(i)}function C(i,E,o){B.get(i)[E]=o}function Q(){B=new WeakMap}return{has:A,get:I,remove:g,update:C,dispose:Q}}function sG(B,A){return B.groupOrder!==A.groupOrder?B.groupOrder-A.groupOrder:B.renderOrder!==A.renderOrder?B.renderOrder-A.renderOrder:B.material.id!==A.material.id?B.material.id-A.material.id:B.z!==A.z?B.z-A.z:B.id-A.id}function gh(B,A){return B.groupOrder!==A.groupOrder?B.groupOrder-A.groupOrder:B.renderOrder!==A.renderOrder?B.renderOrder-A.renderOrder:B.z!==A.z?A.z-B.z:B.id-A.id}function Ch(){let B=[],A=0,I=[],g=[],C=[];function Q(){A=0,I.length=0,g.length=0,C.length=0}function i(s,a,n,c,w,h){let r=B[A];return r===void 0?(r={id:s.id,object:s,geometry:a,material:n,groupOrder:c,renderOrder:s.renderOrder,z:w,group:h},B[A]=r):(r.id=s.id,r.object=s,r.geometry=a,r.material=n,r.groupOrder=c,r.renderOrder=s.renderOrder,r.z=w,r.group=h),A++,r}function E(s,a,n,c,w,h){let r=i(s,a,n,c,w,h);n.transmission>0?g.push(r):n.transparent===!0?C.push(r):I.push(r)}function o(s,a,n,c,w,h){let r=i(s,a,n,c,w,h);n.transmission>0?g.unshift(r):n.transparent===!0?C.unshift(r):I.unshift(r)}function t(s,a){I.length>1&&I.sort(s||sG),g.length>1&&g.sort(a||gh),C.length>1&&C.sort(a||gh)}function e(){for(let s=A,a=B.length;s<a;s++){let n=B[s];if(n.id===null)break;n.id=null,n.object=null,n.geometry=null,n.material=null,n.group=null}}return{opaque:I,transmissive:g,transparent:C,init:Q,push:E,unshift:o,finish:e,sort:t}}function aG(){let B=new WeakMap;function A(g,C){let Q=B.get(g),i;return Q===void 0?(i=new Ch,B.set(g,[i])):C>=Q.length?(i=new Ch,Q.push(i)):i=Q[C],i}function I(){B=new WeakMap}return{get:A,dispose:I}}function nG(){let B={};return{get:function(A){if(B[A.id]!==void 0)return B[A.id];let I;switch(A.type){case"DirectionalLight":I={direction:new f,color:new fA};break;case"SpotLight":I={position:new f,direction:new f,color:new fA,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":I={position:new f,color:new fA,distance:0,decay:0};break;case"HemisphereLight":I={direction:new f,skyColor:new fA,groundColor:new fA};break;case"RectAreaLight":I={color:new fA,position:new f,halfWidth:new f,halfHeight:new f};break}return B[A.id]=I,I}}}function DG(){let B={};return{get:function(A){if(B[A.id]!==void 0)return B[A.id];let I;switch(A.type){case"DirectionalLight":I={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new WA};break;case"SpotLight":I={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new WA};break;case"PointLight":I={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new WA,shadowCameraNear:1,shadowCameraFar:1e3};break}return B[A.id]=I,I}}}var rG=0;function hG(B,A){return(A.castShadow?2:0)-(B.castShadow?2:0)+(A.map?1:0)-(B.map?1:0)}function cG(B){let A=new nG,I=DG(),g={version:0,hash:{directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1,numLightProbes:-1},ambient:[0,0,0],probe:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0,numLightProbes:0};for(let t=0;t<9;t++)g.probe.push(new f);let C=new f,Q=new YA,i=new YA;function E(t){let e=0,s=0,a=0;for(let M=0;M<9;M++)g.probe[M].set(0,0,0);let n=0,c=0,w=0,h=0,r=0,k=0,l=0,S=0,U=0,N=0,p=0;t.sort(hG);for(let M=0,G=t.length;M<G;M++){let u=t[M],m=u.color,O=u.intensity,v=u.distance,X=u.shadow&&u.shadow.map?u.shadow.map.texture:null;if(u.isAmbientLight)e+=m.r*O,s+=m.g*O,a+=m.b*O;else if(u.isLightProbe){for(let j=0;j<9;j++)g.probe[j].addScaledVector(u.sh.coefficients[j],O);p++}else if(u.isDirectionalLight){let j=A.get(u);if(j.color.copy(u.color).multiplyScalar(u.intensity),u.castShadow){let iA=u.shadow,P=I.get(u);P.shadowIntensity=iA.intensity,P.shadowBias=iA.bias,P.shadowNormalBias=iA.normalBias,P.shadowRadius=iA.radius,P.shadowMapSize=iA.mapSize,g.directionalShadow[n]=P,g.directionalShadowMap[n]=X,g.directionalShadowMatrix[n]=u.shadow.matrix,k++}g.directional[n]=j,n++}else if(u.isSpotLight){let j=A.get(u);j.position.setFromMatrixPosition(u.matrixWorld),j.color.copy(m).multiplyScalar(O),j.distance=v,j.coneCos=Math.cos(u.angle),j.penumbraCos=Math.cos(u.angle*(1-u.penumbra)),j.decay=u.decay,g.spot[w]=j;let iA=u.shadow;if(u.map&&(g.spotLightMap[U]=u.map,U++,iA.updateMatrices(u),u.castShadow&&N++),g.spotLightMatrix[w]=iA.matrix,u.castShadow){let P=I.get(u);P.shadowIntensity=iA.intensity,P.shadowBias=iA.bias,P.shadowNormalBias=iA.normalBias,P.shadowRadius=iA.radius,P.shadowMapSize=iA.mapSize,g.spotShadow[w]=P,g.spotShadowMap[w]=X,S++}w++}else if(u.isRectAreaLight){let j=A.get(u);j.color.copy(m).multiplyScalar(O),j.halfWidth.set(u.width*.5,0,0),j.halfHeight.set(0,u.height*.5,0),g.rectArea[h]=j,h++}else if(u.isPointLight){let j=A.get(u);if(j.color.copy(u.color).multiplyScalar(u.intensity),j.distance=u.distance,j.decay=u.decay,u.castShadow){let iA=u.shadow,P=I.get(u);P.shadowIntensity=iA.intensity,P.shadowBias=iA.bias,P.shadowNormalBias=iA.normalBias,P.shadowRadius=iA.radius,P.shadowMapSize=iA.mapSize,P.shadowCameraNear=iA.camera.near,P.shadowCameraFar=iA.camera.far,g.pointShadow[c]=P,g.pointShadowMap[c]=X,g.pointShadowMatrix[c]=u.shadow.matrix,l++}g.point[c]=j,c++}else if(u.isHemisphereLight){let j=A.get(u);j.skyColor.copy(u.color).multiplyScalar(O),j.groundColor.copy(u.groundColor).multiplyScalar(O),g.hemi[r]=j,r++}}h>0&&(B.has("OES_texture_float_linear")===!0?(g.rectAreaLTC1=aA.LTC_FLOAT_1,g.rectAreaLTC2=aA.LTC_FLOAT_2):(g.rectAreaLTC1=aA.LTC_HALF_1,g.rectAreaLTC2=aA.LTC_HALF_2)),g.ambient[0]=e,g.ambient[1]=s,g.ambient[2]=a;let d=g.hash;(d.directionalLength!==n||d.pointLength!==c||d.spotLength!==w||d.rectAreaLength!==h||d.hemiLength!==r||d.numDirectionalShadows!==k||d.numPointShadows!==l||d.numSpotShadows!==S||d.numSpotMaps!==U||d.numLightProbes!==p)&&(g.directional.length=n,g.spot.length=w,g.rectArea.length=h,g.point.length=c,g.hemi.length=r,g.directionalShadow.length=k,g.directionalShadowMap.length=k,g.pointShadow.length=l,g.pointShadowMap.length=l,g.spotShadow.length=S,g.spotShadowMap.length=S,g.directionalShadowMatrix.length=k,g.pointShadowMatrix.length=l,g.spotLightMatrix.length=S+U-N,g.spotLightMap.length=U,g.numSpotLightShadowsWithMaps=N,g.numLightProbes=p,d.directionalLength=n,d.pointLength=c,d.spotLength=w,d.rectAreaLength=h,d.hemiLength=r,d.numDirectionalShadows=k,d.numPointShadows=l,d.numSpotShadows=S,d.numSpotMaps=U,d.numLightProbes=p,g.version=rG++)}function o(t,e){let s=0,a=0,n=0,c=0,w=0,h=e.matrixWorldInverse;for(let r=0,k=t.length;r<k;r++){let l=t[r];if(l.isDirectionalLight){let S=g.directional[s];S.direction.setFromMatrixPosition(l.matrixWorld),C.setFromMatrixPosition(l.target.matrixWorld),S.direction.sub(C),S.direction.transformDirection(h),s++}else if(l.isSpotLight){let S=g.spot[n];S.position.setFromMatrixPosition(l.matrixWorld),S.position.applyMatrix4(h),S.direction.setFromMatrixPosition(l.matrixWorld),C.setFromMatrixPosition(l.target.matrixWorld),S.direction.sub(C),S.direction.transformDirection(h),n++}else if(l.isRectAreaLight){let S=g.rectArea[c];S.position.setFromMatrixPosition(l.matrixWorld),S.position.applyMatrix4(h),i.identity(),Q.copy(l.matrixWorld),Q.premultiply(h),i.extractRotation(Q),S.halfWidth.set(l.width*.5,0,0),S.halfHeight.set(0,l.height*.5,0),S.halfWidth.applyMatrix4(i),S.halfHeight.applyMatrix4(i),c++}else if(l.isPointLight){let S=g.point[a];S.position.setFromMatrixPosition(l.matrixWorld),S.position.applyMatrix4(h),a++}else if(l.isHemisphereLight){let S=g.hemi[w];S.direction.setFromMatrixPosition(l.matrixWorld),S.direction.transformDirection(h),w++}}}return{setup:E,setupView:o,state:g}}function Bh(B){let A=new cG(B),I=[],g=[];function C(e){t.camera=e,I.length=0,g.length=0}function Q(e){I.push(e)}function i(e){g.push(e)}function E(){A.setup(I)}function o(e){A.setupView(I,e)}let t={lightsArray:I,shadowsArray:g,camera:null,lights:A,transmissionRenderTarget:{}};return{init:C,state:t,setupLights:E,setupLightsView:o,pushLight:Q,pushShadow:i}}function wG(B){let A=new WeakMap;function I(C,Q=0){let i=A.get(C),E;return i===void 0?(E=new Bh(B),A.set(C,[E])):Q>=i.length?(E=new Bh(B),i.push(E)):E=i[Q],E}function g(){A=new WeakMap}return{get:I,dispose:g}}var SG=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,lG=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
#include <packing>
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = unpackRGBATo2Half( texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution ) );
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = unpackRGBAToDepth( texture2D( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution ) );
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( squared_mean - mean * mean );
	gl_FragColor = pack2HalfToRGBA( vec2( mean, std_dev ) );
}`;function yG(B,A,I){let g=new wQ,C=new WA,Q=new WA,i=new tI,E=new Qt({depthPacking:yr}),o=new it,t={},e=I.maxTextureSize,s={[Vg]:ag,[ag]:Vg,[Yg]:Yg},a=new Ug({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new WA},radius:{value:4}},vertexShader:SG,fragmentShader:lG}),n=a.clone();n.defines.HORIZONTAL_PASS=1;let c=new vI;c.setAttribute("position",new bI(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let w=new OI(c,a),h=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=eE;let r=this.type;this.render=function(N,p,d){if(h.enabled===!1||h.autoUpdate===!1&&h.needsUpdate===!1||N.length===0)return;let M=B.getRenderTarget(),G=B.getActiveCubeFace(),u=B.getActiveMipmapLevel(),m=B.state;m.setBlending(YC),m.buffers.depth.getReversed()===!0?m.buffers.color.setClear(0,0,0,0):m.buffers.color.setClear(1,1,1,1),m.buffers.depth.setTest(!0),m.setScissorTest(!1);let O=r!==tC&&this.type===tC,v=r===tC&&this.type!==tC;for(let X=0,j=N.length;X<j;X++){let iA=N[X],P=iA.shadow;if(P===void 0){console.warn("THREE.WebGLShadowMap:",iA,"has no shadow.");continue}if(P.autoUpdate===!1&&P.needsUpdate===!1)continue;C.copy(P.mapSize);let eA=P.getFrameExtents();if(C.multiply(eA),Q.copy(P.mapSize),(C.x>e||C.y>e)&&(C.x>e&&(Q.x=Math.floor(e/eA.x),C.x=Q.x*eA.x,P.mapSize.x=Q.x),C.y>e&&(Q.y=Math.floor(e/eA.y),C.y=Q.y*eA.y,P.mapSize.y=Q.y)),P.map===null||O===!0||v===!0){let FA=this.type!==tC?{minFilter:gg,magFilter:gg}:{};P.map!==null&&P.map.dispose(),P.map=new fg(C.x,C.y,FA),P.map.texture.name=iA.name+".shadowMap",P.camera.updateProjectionMatrix()}B.setRenderTarget(P.map),B.clear();let wA=P.getViewportCount();for(let FA=0;FA<wA;FA++){let XA=P.getViewport(FA);i.set(Q.x*XA.x,Q.y*XA.y,Q.x*XA.z,Q.y*XA.w),m.viewport(i),P.updateMatrices(iA,FA),g=P.getFrustum(),S(p,d,P.camera,iA,this.type)}P.isPointLightShadow!==!0&&this.type===tC&&k(P,d),P.needsUpdate=!1}r=this.type,h.needsUpdate=!1,B.setRenderTarget(M,G,u)};function k(N,p){let d=A.update(w);a.defines.VSM_SAMPLES!==N.blurSamples&&(a.defines.VSM_SAMPLES=N.blurSamples,n.defines.VSM_SAMPLES=N.blurSamples,a.needsUpdate=!0,n.needsUpdate=!0),N.mapPass===null&&(N.mapPass=new fg(C.x,C.y)),a.uniforms.shadow_pass.value=N.map.texture,a.uniforms.resolution.value=N.mapSize,a.uniforms.radius.value=N.radius,B.setRenderTarget(N.mapPass),B.clear(),B.renderBufferDirect(p,null,d,a,w,null),n.uniforms.shadow_pass.value=N.mapPass.texture,n.uniforms.resolution.value=N.mapSize,n.uniforms.radius.value=N.radius,B.setRenderTarget(N.map),B.clear(),B.renderBufferDirect(p,null,d,n,w,null)}function l(N,p,d,M){let G=null,u=d.isPointLight===!0?N.customDistanceMaterial:N.customDepthMaterial;if(u!==void 0)G=u;else if(G=d.isPointLight===!0?o:E,B.localClippingEnabled&&p.clipShadows===!0&&Array.isArray(p.clippingPlanes)&&p.clippingPlanes.length!==0||p.displacementMap&&p.displacementScale!==0||p.alphaMap&&p.alphaTest>0||p.map&&p.alphaTest>0||p.alphaToCoverage===!0){let m=G.uuid,O=p.uuid,v=t[m];v===void 0&&(v={},t[m]=v);let X=v[O];X===void 0&&(X=G.clone(),v[O]=X,p.addEventListener("dispose",U)),G=X}if(G.visible=p.visible,G.wireframe=p.wireframe,M===tC?G.side=p.shadowSide!==null?p.shadowSide:p.side:G.side=p.shadowSide!==null?p.shadowSide:s[p.side],G.alphaMap=p.alphaMap,G.alphaTest=p.alphaToCoverage===!0?.5:p.alphaTest,G.map=p.map,G.clipShadows=p.clipShadows,G.clippingPlanes=p.clippingPlanes,G.clipIntersection=p.clipIntersection,G.displacementMap=p.displacementMap,G.displacementScale=p.displacementScale,G.displacementBias=p.displacementBias,G.wireframeLinewidth=p.wireframeLinewidth,G.linewidth=p.linewidth,d.isPointLight===!0&&G.isMeshDistanceMaterial===!0){let m=B.properties.get(G);m.light=d}return G}function S(N,p,d,M,G){if(N.visible===!1)return;if(N.layers.test(p.layers)&&(N.isMesh||N.isLine||N.isPoints)&&(N.castShadow||N.receiveShadow&&G===tC)&&(!N.frustumCulled||g.intersectsObject(N))){N.modelViewMatrix.multiplyMatrices(d.matrixWorldInverse,N.matrixWorld);let O=A.update(N),v=N.material;if(Array.isArray(v)){let X=O.groups;for(let j=0,iA=X.length;j<iA;j++){let P=X[j],eA=v[P.materialIndex];if(eA&&eA.visible){let wA=l(N,eA,M,G);N.onBeforeShadow(B,N,p,d,O,wA,P),B.renderBufferDirect(d,null,O,wA,N,P),N.onAfterShadow(B,N,p,d,O,wA,P)}}}else if(v.visible){let X=l(N,v,M,G);N.onBeforeShadow(B,N,p,d,O,X,null),B.renderBufferDirect(d,null,O,X,N,null),N.onAfterShadow(B,N,p,d,O,X,null)}}let m=N.children;for(let O=0,v=m.length;O<v;O++)S(m[O],p,d,M,G)}function U(N){N.target.removeEventListener("dispose",U);for(let d in t){let M=t[d],G=N.target.uuid;G in M&&(M[G].dispose(),delete M[G])}}}var GG={[rt]:MQ,[ht]:St,[ct]:lt,[cB]:wt,[MQ]:rt,[St]:ht,[lt]:ct,[wt]:cB};function kG(B,A){function I(){let q=!1,QA=new tI,tA=null,lA=new tI(0,0,0,0);return{setMask:function(gA){tA!==gA&&!q&&(B.colorMask(gA,gA,gA,gA),tA=gA)},setLocked:function(gA){q=gA},setClear:function(gA,$,GA,OA,GI){GI===!0&&(gA*=OA,$*=OA,GA*=OA),QA.set(gA,$,GA,OA),lA.equals(QA)===!1&&(B.clearColor(gA,$,GA,OA),lA.copy(QA))},reset:function(){q=!1,tA=null,lA.set(-1,0,0,0)}}}function g(){let q=!1,QA=!1,tA=null,lA=null,gA=null;return{setReversed:function($){if(QA!==$){let GA=A.get("EXT_clip_control");$?GA.clipControlEXT(GA.LOWER_LEFT_EXT,GA.ZERO_TO_ONE_EXT):GA.clipControlEXT(GA.LOWER_LEFT_EXT,GA.NEGATIVE_ONE_TO_ONE_EXT),QA=$;let OA=gA;gA=null,this.setClear(OA)}},getReversed:function(){return QA},setTest:function($){$?W(B.DEPTH_TEST):IA(B.DEPTH_TEST)},setMask:function($){tA!==$&&!q&&(B.depthMask($),tA=$)},setFunc:function($){if(QA&&($=GG[$]),lA!==$){switch($){case rt:B.depthFunc(B.NEVER);break;case MQ:B.depthFunc(B.ALWAYS);break;case ht:B.depthFunc(B.LESS);break;case cB:B.depthFunc(B.LEQUAL);break;case ct:B.depthFunc(B.EQUAL);break;case wt:B.depthFunc(B.GEQUAL);break;case St:B.depthFunc(B.GREATER);break;case lt:B.depthFunc(B.NOTEQUAL);break;default:B.depthFunc(B.LEQUAL)}lA=$}},setLocked:function($){q=$},setClear:function($){gA!==$&&(QA&&($=1-$),B.clearDepth($),gA=$)},reset:function(){q=!1,tA=null,lA=null,gA=null,QA=!1}}}function C(){let q=!1,QA=null,tA=null,lA=null,gA=null,$=null,GA=null,OA=null,GI=null;return{setTest:function(sI){q||(sI?W(B.STENCIL_TEST):IA(B.STENCIL_TEST))},setMask:function(sI){QA!==sI&&!q&&(B.stencilMask(sI),QA=sI)},setFunc:function(sI,rC,AC){(tA!==sI||lA!==rC||gA!==AC)&&(B.stencilFunc(sI,rC,AC),tA=sI,lA=rC,gA=AC)},setOp:function(sI,rC,AC){($!==sI||GA!==rC||OA!==AC)&&(B.stencilOp(sI,rC,AC),$=sI,GA=rC,OA=AC)},setLocked:function(sI){q=sI},setClear:function(sI){GI!==sI&&(B.clearStencil(sI),GI=sI)},reset:function(){q=!1,QA=null,tA=null,lA=null,gA=null,$=null,GA=null,OA=null,GI=null}}}let Q=new I,i=new g,E=new C,o=new WeakMap,t=new WeakMap,e={},s={},a=new WeakMap,n=[],c=null,w=!1,h=null,r=null,k=null,l=null,S=null,U=null,N=null,p=new fA(0,0,0),d=0,M=!1,G=null,u=null,m=null,O=null,v=null,X=B.getParameter(B.MAX_COMBINED_TEXTURE_IMAGE_UNITS),j=!1,iA=0,P=B.getParameter(B.VERSION);P.indexOf("WebGL")!==-1?(iA=parseFloat(/^WebGL (\d)/.exec(P)[1]),j=iA>=1):P.indexOf("OpenGL ES")!==-1&&(iA=parseFloat(/^OpenGL ES (\d)/.exec(P)[1]),j=iA>=2);let eA=null,wA={},FA=B.getParameter(B.SCISSOR_BOX),XA=B.getParameter(B.VIEWPORT),hA=new tI().fromArray(FA),JA=new tI().fromArray(XA);function MA(q,QA,tA,lA){let gA=new Uint8Array(4),$=B.createTexture();B.bindTexture(q,$),B.texParameteri(q,B.TEXTURE_MIN_FILTER,B.NEAREST),B.texParameteri(q,B.TEXTURE_MAG_FILTER,B.NEAREST);for(let GA=0;GA<tA;GA++)q===B.TEXTURE_3D||q===B.TEXTURE_2D_ARRAY?B.texImage3D(QA,0,B.RGBA,1,1,lA,0,B.RGBA,B.UNSIGNED_BYTE,gA):B.texImage2D(QA+GA,0,B.RGBA,1,1,0,B.RGBA,B.UNSIGNED_BYTE,gA);return $}let b={};b[B.TEXTURE_2D]=MA(B.TEXTURE_2D,B.TEXTURE_2D,1),b[B.TEXTURE_CUBE_MAP]=MA(B.TEXTURE_CUBE_MAP,B.TEXTURE_CUBE_MAP_POSITIVE_X,6),b[B.TEXTURE_2D_ARRAY]=MA(B.TEXTURE_2D_ARRAY,B.TEXTURE_2D_ARRAY,1,1),b[B.TEXTURE_3D]=MA(B.TEXTURE_3D,B.TEXTURE_3D,1,1),Q.setClear(0,0,0,1),i.setClear(1),E.setClear(0),W(B.DEPTH_TEST),i.setFunc(cB),pA(!1),DA(Ts),W(B.CULL_FACE),$A(YC);function W(q){e[q]!==!0&&(B.enable(q),e[q]=!0)}function IA(q){e[q]!==!1&&(B.disable(q),e[q]=!1)}function sA(q,QA){return s[q]!==QA?(B.bindFramebuffer(q,QA),s[q]=QA,q===B.DRAW_FRAMEBUFFER&&(s[B.FRAMEBUFFER]=QA),q===B.FRAMEBUFFER&&(s[B.DRAW_FRAMEBUFFER]=QA),!0):!1}function oA(q,QA){let tA=n,lA=!1;if(q){tA=a.get(QA),tA===void 0&&(tA=[],a.set(QA,tA));let gA=q.textures;if(tA.length!==gA.length||tA[0]!==B.COLOR_ATTACHMENT0){for(let $=0,GA=gA.length;$<GA;$++)tA[$]=B.COLOR_ATTACHMENT0+$;tA.length=gA.length,lA=!0}}else tA[0]!==B.BACK&&(tA[0]=B.BACK,lA=!0);lA&&B.drawBuffers(tA)}function LA(q){return c!==q?(B.useProgram(q),c=q,!0):!1}let nI={[PC]:B.FUNC_ADD,[OD]:B.FUNC_SUBTRACT,[_D]:B.FUNC_REVERSE_SUBTRACT};nI[ZD]=B.MIN,nI[vD]=B.MAX;let R={[PD]:B.ZERO,[WD]:B.ONE,[jD]:B.SRC_COLOR,[Wo]:B.SRC_ALPHA,[Ir]:B.SRC_ALPHA_SATURATE,[$D]:B.DST_COLOR,[XD]:B.DST_ALPHA,[VD]:B.ONE_MINUS_SRC_COLOR,[jo]:B.ONE_MINUS_SRC_ALPHA,[Ar]:B.ONE_MINUS_DST_COLOR,[zD]:B.ONE_MINUS_DST_ALPHA,[gr]:B.CONSTANT_COLOR,[Cr]:B.ONE_MINUS_CONSTANT_COLOR,[Br]:B.CONSTANT_ALPHA,[Qr]:B.ONE_MINUS_CONSTANT_ALPHA};function $A(q,QA,tA,lA,gA,$,GA,OA,GI,sI){if(q===YC){w===!0&&(IA(B.BLEND),w=!1);return}if(w===!1&&(W(B.BLEND),w=!0),q!==bD){if(q!==h||sI!==M){if((r!==PC||S!==PC)&&(B.blendEquation(B.FUNC_ADD),r=PC,S=PC),sI)switch(q){case hB:B.blendFuncSeparate(B.ONE,B.ONE_MINUS_SRC_ALPHA,B.ONE,B.ONE_MINUS_SRC_ALPHA);break;case xs:B.blendFunc(B.ONE,B.ONE);break;case bs:B.blendFuncSeparate(B.ZERO,B.ONE_MINUS_SRC_COLOR,B.ZERO,B.ONE);break;case Os:B.blendFuncSeparate(B.DST_COLOR,B.ONE_MINUS_SRC_ALPHA,B.ZERO,B.ONE);break;default:console.error("THREE.WebGLState: Invalid blending: ",q);break}else switch(q){case hB:B.blendFuncSeparate(B.SRC_ALPHA,B.ONE_MINUS_SRC_ALPHA,B.ONE,B.ONE_MINUS_SRC_ALPHA);break;case xs:B.blendFuncSeparate(B.SRC_ALPHA,B.ONE,B.ONE,B.ONE);break;case bs:console.error("THREE.WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case Os:console.error("THREE.WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:console.error("THREE.WebGLState: Invalid blending: ",q);break}k=null,l=null,U=null,N=null,p.set(0,0,0),d=0,h=q,M=sI}return}gA=gA||QA,$=$||tA,GA=GA||lA,(QA!==r||gA!==S)&&(B.blendEquationSeparate(nI[QA],nI[gA]),r=QA,S=gA),(tA!==k||lA!==l||$!==U||GA!==N)&&(B.blendFuncSeparate(R[tA],R[lA],R[$],R[GA]),k=tA,l=lA,U=$,N=GA),(OA.equals(p)===!1||GI!==d)&&(B.blendColor(OA.r,OA.g,OA.b,GI),p.copy(OA),d=GI),h=q,M=!1}function TA(q,QA){q.side===Yg?IA(B.CULL_FACE):W(B.CULL_FACE);let tA=q.side===ag;QA&&(tA=!tA),pA(tA),q.blending===hB&&q.transparent===!1?$A(YC):$A(q.blending,q.blendEquation,q.blendSrc,q.blendDst,q.blendEquationAlpha,q.blendSrcAlpha,q.blendDstAlpha,q.blendColor,q.blendAlpha,q.premultipliedAlpha),i.setFunc(q.depthFunc),i.setTest(q.depthTest),i.setMask(q.depthWrite),Q.setMask(q.colorWrite);let lA=q.stencilWrite;E.setTest(lA),lA&&(E.setMask(q.stencilWriteMask),E.setFunc(q.stencilFunc,q.stencilRef,q.stencilFuncMask),E.setOp(q.stencilFail,q.stencilZFail,q.stencilZPass)),kA(q.polygonOffset,q.polygonOffsetFactor,q.polygonOffsetUnits),q.alphaToCoverage===!0?W(B.SAMPLE_ALPHA_TO_COVERAGE):IA(B.SAMPLE_ALPHA_TO_COVERAGE)}function pA(q){G!==q&&(q?B.frontFace(B.CW):B.frontFace(B.CCW),G=q)}function DA(q){q!==HD?(W(B.CULL_FACE),q!==u&&(q===Ts?B.cullFace(B.BACK):q===TD?B.cullFace(B.FRONT):B.cullFace(B.FRONT_AND_BACK))):IA(B.CULL_FACE),u=q}function NI(q){q!==m&&(j&&B.lineWidth(q),m=q)}function kA(q,QA,tA){q?(W(B.POLYGON_OFFSET_FILL),(O!==QA||v!==tA)&&(B.polygonOffset(QA,tA),O=QA,v=tA)):IA(B.POLYGON_OFFSET_FILL)}function jA(q){q?W(B.SCISSOR_TEST):IA(B.SCISSOR_TEST)}function jI(q){q===void 0&&(q=B.TEXTURE0+X-1),eA!==q&&(B.activeTexture(q),eA=q)}function qI(q,QA,tA){tA===void 0&&(eA===null?tA=B.TEXTURE0+X-1:tA=eA);let lA=wA[tA];lA===void 0&&(lA={type:void 0,texture:void 0},wA[tA]=lA),(lA.type!==q||lA.texture!==QA)&&(eA!==tA&&(B.activeTexture(tA),eA=tA),B.bindTexture(q,QA||b[q]),lA.type=q,lA.texture=QA)}function F(){let q=wA[eA];q!==void 0&&q.type!==void 0&&(B.bindTexture(q.type,null),q.type=void 0,q.texture=void 0)}function y(){try{B.compressedTexImage2D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function x(){try{B.compressedTexImage3D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function z(){try{B.texSubImage2D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function AA(){try{B.texSubImage3D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function V(){try{B.compressedTexSubImage2D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function RA(){try{B.compressedTexSubImage3D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function EA(){try{B.texStorage2D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function KA(){try{B.texStorage3D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function UA(){try{B.texImage2D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function BA(){try{B.texImage3D(...arguments)}catch(q){console.error("THREE.WebGLState:",q)}}function cA(q){hA.equals(q)===!1&&(B.scissor(q.x,q.y,q.z,q.w),hA.copy(q))}function HA(q){JA.equals(q)===!1&&(B.viewport(q.x,q.y,q.z,q.w),JA.copy(q))}function NA(q,QA){let tA=t.get(QA);tA===void 0&&(tA=new WeakMap,t.set(QA,tA));let lA=tA.get(q);lA===void 0&&(lA=B.getUniformBlockIndex(QA,q.name),tA.set(q,lA))}function nA(q,QA){let lA=t.get(QA).get(q);o.get(QA)!==lA&&(B.uniformBlockBinding(QA,lA,q.__bindingPointIndex),o.set(QA,lA))}function PA(){B.disable(B.BLEND),B.disable(B.CULL_FACE),B.disable(B.DEPTH_TEST),B.disable(B.POLYGON_OFFSET_FILL),B.disable(B.SCISSOR_TEST),B.disable(B.STENCIL_TEST),B.disable(B.SAMPLE_ALPHA_TO_COVERAGE),B.blendEquation(B.FUNC_ADD),B.blendFunc(B.ONE,B.ZERO),B.blendFuncSeparate(B.ONE,B.ZERO,B.ONE,B.ZERO),B.blendColor(0,0,0,0),B.colorMask(!0,!0,!0,!0),B.clearColor(0,0,0,0),B.depthMask(!0),B.depthFunc(B.LESS),i.setReversed(!1),B.clearDepth(1),B.stencilMask(4294967295),B.stencilFunc(B.ALWAYS,0,4294967295),B.stencilOp(B.KEEP,B.KEEP,B.KEEP),B.clearStencil(0),B.cullFace(B.BACK),B.frontFace(B.CCW),B.polygonOffset(0,0),B.activeTexture(B.TEXTURE0),B.bindFramebuffer(B.FRAMEBUFFER,null),B.bindFramebuffer(B.DRAW_FRAMEBUFFER,null),B.bindFramebuffer(B.READ_FRAMEBUFFER,null),B.useProgram(null),B.lineWidth(1),B.scissor(0,0,B.canvas.width,B.canvas.height),B.viewport(0,0,B.canvas.width,B.canvas.height),e={},eA=null,wA={},s={},a=new WeakMap,n=[],c=null,w=!1,h=null,r=null,k=null,l=null,S=null,U=null,N=null,p=new fA(0,0,0),d=0,M=!1,G=null,u=null,m=null,O=null,v=null,hA.set(0,0,B.canvas.width,B.canvas.height),JA.set(0,0,B.canvas.width,B.canvas.height),Q.reset(),i.reset(),E.reset()}return{buffers:{color:Q,depth:i,stencil:E},enable:W,disable:IA,bindFramebuffer:sA,drawBuffers:oA,useProgram:LA,setBlending:$A,setMaterial:TA,setFlipSided:pA,setCullFace:DA,setLineWidth:NI,setPolygonOffset:kA,setScissorTest:jA,activeTexture:jI,bindTexture:qI,unbindTexture:F,compressedTexImage2D:y,compressedTexImage3D:x,texImage2D:UA,texImage3D:BA,updateUBOMapping:NA,uniformBlockBinding:nA,texStorage2D:EA,texStorage3D:KA,texSubImage2D:z,texSubImage3D:AA,compressedTexSubImage2D:V,compressedTexSubImage3D:RA,scissor:cA,viewport:HA,reset:PA}}function MG(B,A,I,g,C,Q,i){let E=A.has("WEBGL_multisampled_render_to_texture")?A.get("WEBGL_multisampled_render_to_texture"):null,o=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),t=new WA,e=new WeakMap,s,a=new WeakMap,n=!1;try{n=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function c(F,y){return n?new OffscreenCanvas(F,y):eQ("canvas")}function w(F,y,x){let z=1,AA=qI(F);if((AA.width>x||AA.height>x)&&(z=x/Math.max(AA.width,AA.height)),z<1)if(typeof HTMLImageElement<"u"&&F instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&F instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&F instanceof ImageBitmap||typeof VideoFrame<"u"&&F instanceof VideoFrame){let V=Math.floor(z*AA.width),RA=Math.floor(z*AA.height);s===void 0&&(s=c(V,RA));let EA=y?c(V,RA):s;return EA.width=V,EA.height=RA,EA.getContext("2d").drawImage(F,0,0,V,RA),console.warn("THREE.WebGLRenderer: Texture has been resized from ("+AA.width+"x"+AA.height+") to ("+V+"x"+RA+")."),EA}else return"data"in F&&console.warn("THREE.WebGLRenderer: Image in DataTexture is too big ("+AA.width+"x"+AA.height+")."),F;return F}function h(F){return F.generateMipmaps}function r(F){B.generateMipmap(F)}function k(F){return F.isWebGLCubeRenderTarget?B.TEXTURE_CUBE_MAP:F.isWebGL3DRenderTarget?B.TEXTURE_3D:F.isWebGLArrayRenderTarget||F.isCompressedArrayTexture?B.TEXTURE_2D_ARRAY:B.TEXTURE_2D}function l(F,y,x,z,AA=!1){if(F!==null){if(B[F]!==void 0)return B[F];console.warn("THREE.WebGLRenderer: Attempt to use non-existing WebGL internal format '"+F+"'")}let V=y;if(y===B.RED&&(x===B.FLOAT&&(V=B.R32F),x===B.HALF_FLOAT&&(V=B.R16F),x===B.UNSIGNED_BYTE&&(V=B.R8)),y===B.RED_INTEGER&&(x===B.UNSIGNED_BYTE&&(V=B.R8UI),x===B.UNSIGNED_SHORT&&(V=B.R16UI),x===B.UNSIGNED_INT&&(V=B.R32UI),x===B.BYTE&&(V=B.R8I),x===B.SHORT&&(V=B.R16I),x===B.INT&&(V=B.R32I)),y===B.RG&&(x===B.FLOAT&&(V=B.RG32F),x===B.HALF_FLOAT&&(V=B.RG16F),x===B.UNSIGNED_BYTE&&(V=B.RG8)),y===B.RG_INTEGER&&(x===B.UNSIGNED_BYTE&&(V=B.RG8UI),x===B.UNSIGNED_SHORT&&(V=B.RG16UI),x===B.UNSIGNED_INT&&(V=B.RG32UI),x===B.BYTE&&(V=B.RG8I),x===B.SHORT&&(V=B.RG16I),x===B.INT&&(V=B.RG32I)),y===B.RGB_INTEGER&&(x===B.UNSIGNED_BYTE&&(V=B.RGB8UI),x===B.UNSIGNED_SHORT&&(V=B.RGB16UI),x===B.UNSIGNED_INT&&(V=B.RGB32UI),x===B.BYTE&&(V=B.RGB8I),x===B.SHORT&&(V=B.RGB16I),x===B.INT&&(V=B.RGB32I)),y===B.RGBA_INTEGER&&(x===B.UNSIGNED_BYTE&&(V=B.RGBA8UI),x===B.UNSIGNED_SHORT&&(V=B.RGBA16UI),x===B.UNSIGNED_INT&&(V=B.RGBA32UI),x===B.BYTE&&(V=B.RGBA8I),x===B.SHORT&&(V=B.RGBA16I),x===B.INT&&(V=B.RGBA32I)),y===B.RGB&&(x===B.UNSIGNED_INT_5_9_9_9_REV&&(V=B.RGB9_E5),x===B.UNSIGNED_INT_10F_11F_11F_REV&&(V=B.R11F_G11F_B10F)),y===B.RGBA){let RA=AA?Li:QI.getTransfer(z);x===B.FLOAT&&(V=B.RGBA32F),x===B.HALF_FLOAT&&(V=B.RGBA16F),x===B.UNSIGNED_BYTE&&(V=RA===rI?B.SRGB8_ALPHA8:B.RGBA8),x===B.UNSIGNED_SHORT_4_4_4_4&&(V=B.RGBA4),x===B.UNSIGNED_SHORT_5_5_5_1&&(V=B.RGB5_A1)}return(V===B.R16F||V===B.R32F||V===B.RG16F||V===B.RG32F||V===B.RGBA16F||V===B.RGBA32F)&&A.get("EXT_color_buffer_float"),V}function S(F,y){let x;return F?y===null||y===eC||y===FQ?x=B.DEPTH24_STENCIL8:y===qg?x=B.DEPTH32F_STENCIL8:y===UQ&&(x=B.DEPTH24_STENCIL8,console.warn("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):y===null||y===eC||y===FQ?x=B.DEPTH_COMPONENT24:y===qg?x=B.DEPTH_COMPONENT32F:y===UQ&&(x=B.DEPTH_COMPONENT16),x}function U(F,y){return h(F)===!0||F.isFramebufferTexture&&F.minFilter!==gg&&F.minFilter!==eg?Math.log2(Math.max(y.width,y.height))+1:F.mipmaps!==void 0&&F.mipmaps.length>0?F.mipmaps.length:F.isCompressedTexture&&Array.isArray(F.image)?y.mipmaps.length:1}function N(F){let y=F.target;y.removeEventListener("dispose",N),d(y),y.isVideoTexture&&e.delete(y)}function p(F){let y=F.target;y.removeEventListener("dispose",p),G(y)}function d(F){let y=g.get(F);if(y.__webglInit===void 0)return;let x=F.source,z=a.get(x);if(z){let AA=z[y.__cacheKey];AA.usedTimes--,AA.usedTimes===0&&M(F),Object.keys(z).length===0&&a.delete(x)}g.remove(F)}function M(F){let y=g.get(F);B.deleteTexture(y.__webglTexture);let x=F.source,z=a.get(x);delete z[y.__cacheKey],i.memory.textures--}function G(F){let y=g.get(F);if(F.depthTexture&&(F.depthTexture.dispose(),g.remove(F.depthTexture)),F.isWebGLCubeRenderTarget)for(let z=0;z<6;z++){if(Array.isArray(y.__webglFramebuffer[z]))for(let AA=0;AA<y.__webglFramebuffer[z].length;AA++)B.deleteFramebuffer(y.__webglFramebuffer[z][AA]);else B.deleteFramebuffer(y.__webglFramebuffer[z]);y.__webglDepthbuffer&&B.deleteRenderbuffer(y.__webglDepthbuffer[z])}else{if(Array.isArray(y.__webglFramebuffer))for(let z=0;z<y.__webglFramebuffer.length;z++)B.deleteFramebuffer(y.__webglFramebuffer[z]);else B.deleteFramebuffer(y.__webglFramebuffer);if(y.__webglDepthbuffer&&B.deleteRenderbuffer(y.__webglDepthbuffer),y.__webglMultisampledFramebuffer&&B.deleteFramebuffer(y.__webglMultisampledFramebuffer),y.__webglColorRenderbuffer)for(let z=0;z<y.__webglColorRenderbuffer.length;z++)y.__webglColorRenderbuffer[z]&&B.deleteRenderbuffer(y.__webglColorRenderbuffer[z]);y.__webglDepthRenderbuffer&&B.deleteRenderbuffer(y.__webglDepthRenderbuffer)}let x=F.textures;for(let z=0,AA=x.length;z<AA;z++){let V=g.get(x[z]);V.__webglTexture&&(B.deleteTexture(V.__webglTexture),i.memory.textures--),g.remove(x[z])}g.remove(F)}let u=0;function m(){u=0}function O(){let F=u;return F>=C.maxTextures&&console.warn("THREE.WebGLTextures: Trying to use "+F+" texture units while this GPU supports only "+C.maxTextures),u+=1,F}function v(F){let y=[];return y.push(F.wrapS),y.push(F.wrapT),y.push(F.wrapR||0),y.push(F.magFilter),y.push(F.minFilter),y.push(F.anisotropy),y.push(F.internalFormat),y.push(F.format),y.push(F.type),y.push(F.generateMipmaps),y.push(F.premultiplyAlpha),y.push(F.flipY),y.push(F.unpackAlignment),y.push(F.colorSpace),y.join()}function X(F,y){let x=g.get(F);if(F.isVideoTexture&&jA(F),F.isRenderTargetTexture===!1&&F.isExternalTexture!==!0&&F.version>0&&x.__version!==F.version){let z=F.image;if(z===null)console.warn("THREE.WebGLRenderer: Texture marked for update but no image data found.");else if(z.complete===!1)console.warn("THREE.WebGLRenderer: Texture marked for update but image is incomplete");else{b(x,F,y);return}}else F.isExternalTexture&&(x.__webglTexture=F.sourceTexture?F.sourceTexture:null);I.bindTexture(B.TEXTURE_2D,x.__webglTexture,B.TEXTURE0+y)}function j(F,y){let x=g.get(F);if(F.isRenderTargetTexture===!1&&F.version>0&&x.__version!==F.version){b(x,F,y);return}I.bindTexture(B.TEXTURE_2D_ARRAY,x.__webglTexture,B.TEXTURE0+y)}function iA(F,y){let x=g.get(F);if(F.isRenderTargetTexture===!1&&F.version>0&&x.__version!==F.version){b(x,F,y);return}I.bindTexture(B.TEXTURE_3D,x.__webglTexture,B.TEXTURE0+y)}function P(F,y){let x=g.get(F);if(F.version>0&&x.__version!==F.version){W(x,F,y);return}I.bindTexture(B.TEXTURE_CUBE_MAP,x.__webglTexture,B.TEXTURE0+y)}let eA={[WC]:B.REPEAT,[gC]:B.CLAMP_TO_EDGE,[oQ]:B.MIRRORED_REPEAT},wA={[gg]:B.NEAREST,[kt]:B.NEAREST_MIPMAP_NEAREST,[pB]:B.NEAREST_MIPMAP_LINEAR,[eg]:B.LINEAR,[KQ]:B.LINEAR_MIPMAP_NEAREST,[Xg]:B.LINEAR_MIPMAP_LINEAR},FA={[kr]:B.NEVER,[Jr]:B.ALWAYS,[Mr]:B.LESS,[Ia]:B.LEQUAL,[Kr]:B.EQUAL,[Fr]:B.GEQUAL,[Ur]:B.GREATER,[Nr]:B.NOTEQUAL};function XA(F,y){if(y.type===qg&&A.has("OES_texture_float_linear")===!1&&(y.magFilter===eg||y.magFilter===KQ||y.magFilter===pB||y.magFilter===Xg||y.minFilter===eg||y.minFilter===KQ||y.minFilter===pB||y.minFilter===Xg)&&console.warn("THREE.WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device."),B.texParameteri(F,B.TEXTURE_WRAP_S,eA[y.wrapS]),B.texParameteri(F,B.TEXTURE_WRAP_T,eA[y.wrapT]),(F===B.TEXTURE_3D||F===B.TEXTURE_2D_ARRAY)&&B.texParameteri(F,B.TEXTURE_WRAP_R,eA[y.wrapR]),B.texParameteri(F,B.TEXTURE_MAG_FILTER,wA[y.magFilter]),B.texParameteri(F,B.TEXTURE_MIN_FILTER,wA[y.minFilter]),y.compareFunction&&(B.texParameteri(F,B.TEXTURE_COMPARE_MODE,B.COMPARE_REF_TO_TEXTURE),B.texParameteri(F,B.TEXTURE_COMPARE_FUNC,FA[y.compareFunction])),A.has("EXT_texture_filter_anisotropic")===!0){if(y.magFilter===gg||y.minFilter!==pB&&y.minFilter!==Xg||y.type===qg&&A.has("OES_texture_float_linear")===!1)return;if(y.anisotropy>1||g.get(y).__currentAnisotropy){let x=A.get("EXT_texture_filter_anisotropic");B.texParameterf(F,x.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(y.anisotropy,C.getMaxAnisotropy())),g.get(y).__currentAnisotropy=y.anisotropy}}}function hA(F,y){let x=!1;F.__webglInit===void 0&&(F.__webglInit=!0,y.addEventListener("dispose",N));let z=y.source,AA=a.get(z);AA===void 0&&(AA={},a.set(z,AA));let V=v(y);if(V!==F.__cacheKey){AA[V]===void 0&&(AA[V]={texture:B.createTexture(),usedTimes:0},i.memory.textures++,x=!0),AA[V].usedTimes++;let RA=AA[F.__cacheKey];RA!==void 0&&(AA[F.__cacheKey].usedTimes--,RA.usedTimes===0&&M(y)),F.__cacheKey=V,F.__webglTexture=AA[V].texture}return x}function JA(F,y,x){return Math.floor(Math.floor(F/x)/y)}function MA(F,y,x,z){let V=F.updateRanges;if(V.length===0)I.texSubImage2D(B.TEXTURE_2D,0,0,0,y.width,y.height,x,z,y.data);else{V.sort((BA,cA)=>BA.start-cA.start);let RA=0;for(let BA=1;BA<V.length;BA++){let cA=V[RA],HA=V[BA],NA=cA.start+cA.count,nA=JA(HA.start,y.width,4),PA=JA(cA.start,y.width,4);HA.start<=NA+1&&nA===PA&&JA(HA.start+HA.count-1,y.width,4)===nA?cA.count=Math.max(cA.count,HA.start+HA.count-cA.start):(++RA,V[RA]=HA)}V.length=RA+1;let EA=B.getParameter(B.UNPACK_ROW_LENGTH),KA=B.getParameter(B.UNPACK_SKIP_PIXELS),UA=B.getParameter(B.UNPACK_SKIP_ROWS);B.pixelStorei(B.UNPACK_ROW_LENGTH,y.width);for(let BA=0,cA=V.length;BA<cA;BA++){let HA=V[BA],NA=Math.floor(HA.start/4),nA=Math.ceil(HA.count/4),PA=NA%y.width,q=Math.floor(NA/y.width),QA=nA,tA=1;B.pixelStorei(B.UNPACK_SKIP_PIXELS,PA),B.pixelStorei(B.UNPACK_SKIP_ROWS,q),I.texSubImage2D(B.TEXTURE_2D,0,PA,q,QA,tA,x,z,y.data)}F.clearUpdateRanges(),B.pixelStorei(B.UNPACK_ROW_LENGTH,EA),B.pixelStorei(B.UNPACK_SKIP_PIXELS,KA),B.pixelStorei(B.UNPACK_SKIP_ROWS,UA)}}function b(F,y,x){let z=B.TEXTURE_2D;(y.isDataArrayTexture||y.isCompressedArrayTexture)&&(z=B.TEXTURE_2D_ARRAY),y.isData3DTexture&&(z=B.TEXTURE_3D);let AA=hA(F,y),V=y.source;I.bindTexture(z,F.__webglTexture,B.TEXTURE0+x);let RA=g.get(V);if(V.version!==RA.__version||AA===!0){I.activeTexture(B.TEXTURE0+x);let EA=QI.getPrimaries(QI.workingColorSpace),KA=y.colorSpace===LC?null:QI.getPrimaries(y.colorSpace),UA=y.colorSpace===LC||EA===KA?B.NONE:B.BROWSER_DEFAULT_WEBGL;B.pixelStorei(B.UNPACK_FLIP_Y_WEBGL,y.flipY),B.pixelStorei(B.UNPACK_PREMULTIPLY_ALPHA_WEBGL,y.premultiplyAlpha),B.pixelStorei(B.UNPACK_ALIGNMENT,y.unpackAlignment),B.pixelStorei(B.UNPACK_COLORSPACE_CONVERSION_WEBGL,UA);let BA=w(y.image,!1,C.maxTextureSize);BA=jI(y,BA);let cA=Q.convert(y.format,y.colorSpace),HA=Q.convert(y.type),NA=l(y.internalFormat,cA,HA,y.colorSpace,y.isVideoTexture);XA(z,y);let nA,PA=y.mipmaps,q=y.isVideoTexture!==!0,QA=RA.__version===void 0||AA===!0,tA=V.dataReady,lA=U(y,BA);if(y.isDepthTexture)NA=S(y.format===JQ,y.type),QA&&(q?I.texStorage2D(B.TEXTURE_2D,1,NA,BA.width,BA.height):I.texImage2D(B.TEXTURE_2D,0,NA,BA.width,BA.height,0,cA,HA,null));else if(y.isDataTexture)if(PA.length>0){q&&QA&&I.texStorage2D(B.TEXTURE_2D,lA,NA,PA[0].width,PA[0].height);for(let gA=0,$=PA.length;gA<$;gA++)nA=PA[gA],q?tA&&I.texSubImage2D(B.TEXTURE_2D,gA,0,0,nA.width,nA.height,cA,HA,nA.data):I.texImage2D(B.TEXTURE_2D,gA,NA,nA.width,nA.height,0,cA,HA,nA.data);y.generateMipmaps=!1}else q?(QA&&I.texStorage2D(B.TEXTURE_2D,lA,NA,BA.width,BA.height),tA&&MA(y,BA,cA,HA)):I.texImage2D(B.TEXTURE_2D,0,NA,BA.width,BA.height,0,cA,HA,BA.data);else if(y.isCompressedTexture)if(y.isCompressedArrayTexture){q&&QA&&I.texStorage3D(B.TEXTURE_2D_ARRAY,lA,NA,PA[0].width,PA[0].height,BA.depth);for(let gA=0,$=PA.length;gA<$;gA++)if(nA=PA[gA],y.format!==Ng)if(cA!==null)if(q){if(tA)if(y.layerUpdates.size>0){let GA=oa(nA.width,nA.height,y.format,y.type);for(let OA of y.layerUpdates){let GI=nA.data.subarray(OA*GA/nA.data.BYTES_PER_ELEMENT,(OA+1)*GA/nA.data.BYTES_PER_ELEMENT);I.compressedTexSubImage3D(B.TEXTURE_2D_ARRAY,gA,0,0,OA,nA.width,nA.height,1,cA,GI)}y.clearLayerUpdates()}else I.compressedTexSubImage3D(B.TEXTURE_2D_ARRAY,gA,0,0,0,nA.width,nA.height,BA.depth,cA,nA.data)}else I.compressedTexImage3D(B.TEXTURE_2D_ARRAY,gA,NA,nA.width,nA.height,BA.depth,0,nA.data,0,0);else console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else q?tA&&I.texSubImage3D(B.TEXTURE_2D_ARRAY,gA,0,0,0,nA.width,nA.height,BA.depth,cA,HA,nA.data):I.texImage3D(B.TEXTURE_2D_ARRAY,gA,NA,nA.width,nA.height,BA.depth,0,cA,HA,nA.data)}else{q&&QA&&I.texStorage2D(B.TEXTURE_2D,lA,NA,PA[0].width,PA[0].height);for(let gA=0,$=PA.length;gA<$;gA++)nA=PA[gA],y.format!==Ng?cA!==null?q?tA&&I.compressedTexSubImage2D(B.TEXTURE_2D,gA,0,0,nA.width,nA.height,cA,nA.data):I.compressedTexImage2D(B.TEXTURE_2D,gA,NA,nA.width,nA.height,0,nA.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):q?tA&&I.texSubImage2D(B.TEXTURE_2D,gA,0,0,nA.width,nA.height,cA,HA,nA.data):I.texImage2D(B.TEXTURE_2D,gA,NA,nA.width,nA.height,0,cA,HA,nA.data)}else if(y.isDataArrayTexture)if(q){if(QA&&I.texStorage3D(B.TEXTURE_2D_ARRAY,lA,NA,BA.width,BA.height,BA.depth),tA)if(y.layerUpdates.size>0){let gA=oa(BA.width,BA.height,y.format,y.type);for(let $ of y.layerUpdates){let GA=BA.data.subarray($*gA/BA.data.BYTES_PER_ELEMENT,($+1)*gA/BA.data.BYTES_PER_ELEMENT);I.texSubImage3D(B.TEXTURE_2D_ARRAY,0,0,0,$,BA.width,BA.height,1,cA,HA,GA)}y.clearLayerUpdates()}else I.texSubImage3D(B.TEXTURE_2D_ARRAY,0,0,0,0,BA.width,BA.height,BA.depth,cA,HA,BA.data)}else I.texImage3D(B.TEXTURE_2D_ARRAY,0,NA,BA.width,BA.height,BA.depth,0,cA,HA,BA.data);else if(y.isData3DTexture)q?(QA&&I.texStorage3D(B.TEXTURE_3D,lA,NA,BA.width,BA.height,BA.depth),tA&&I.texSubImage3D(B.TEXTURE_3D,0,0,0,0,BA.width,BA.height,BA.depth,cA,HA,BA.data)):I.texImage3D(B.TEXTURE_3D,0,NA,BA.width,BA.height,BA.depth,0,cA,HA,BA.data);else if(y.isFramebufferTexture){if(QA)if(q)I.texStorage2D(B.TEXTURE_2D,lA,NA,BA.width,BA.height);else{let gA=BA.width,$=BA.height;for(let GA=0;GA<lA;GA++)I.texImage2D(B.TEXTURE_2D,GA,NA,gA,$,0,cA,HA,null),gA>>=1,$>>=1}}else if(PA.length>0){if(q&&QA){let gA=qI(PA[0]);I.texStorage2D(B.TEXTURE_2D,lA,NA,gA.width,gA.height)}for(let gA=0,$=PA.length;gA<$;gA++)nA=PA[gA],q?tA&&I.texSubImage2D(B.TEXTURE_2D,gA,0,0,cA,HA,nA):I.texImage2D(B.TEXTURE_2D,gA,NA,cA,HA,nA);y.generateMipmaps=!1}else if(q){if(QA){let gA=qI(BA);I.texStorage2D(B.TEXTURE_2D,lA,NA,gA.width,gA.height)}tA&&I.texSubImage2D(B.TEXTURE_2D,0,0,0,cA,HA,BA)}else I.texImage2D(B.TEXTURE_2D,0,NA,cA,HA,BA);h(y)&&r(z),RA.__version=V.version,y.onUpdate&&y.onUpdate(y)}F.__version=y.version}function W(F,y,x){if(y.image.length!==6)return;let z=hA(F,y),AA=y.source;I.bindTexture(B.TEXTURE_CUBE_MAP,F.__webglTexture,B.TEXTURE0+x);let V=g.get(AA);if(AA.version!==V.__version||z===!0){I.activeTexture(B.TEXTURE0+x);let RA=QI.getPrimaries(QI.workingColorSpace),EA=y.colorSpace===LC?null:QI.getPrimaries(y.colorSpace),KA=y.colorSpace===LC||RA===EA?B.NONE:B.BROWSER_DEFAULT_WEBGL;B.pixelStorei(B.UNPACK_FLIP_Y_WEBGL,y.flipY),B.pixelStorei(B.UNPACK_PREMULTIPLY_ALPHA_WEBGL,y.premultiplyAlpha),B.pixelStorei(B.UNPACK_ALIGNMENT,y.unpackAlignment),B.pixelStorei(B.UNPACK_COLORSPACE_CONVERSION_WEBGL,KA);let UA=y.isCompressedTexture||y.image[0].isCompressedTexture,BA=y.image[0]&&y.image[0].isDataTexture,cA=[];for(let $=0;$<6;$++)!UA&&!BA?cA[$]=w(y.image[$],!0,C.maxCubemapSize):cA[$]=BA?y.image[$].image:y.image[$],cA[$]=jI(y,cA[$]);let HA=cA[0],NA=Q.convert(y.format,y.colorSpace),nA=Q.convert(y.type),PA=l(y.internalFormat,NA,nA,y.colorSpace),q=y.isVideoTexture!==!0,QA=V.__version===void 0||z===!0,tA=AA.dataReady,lA=U(y,HA);XA(B.TEXTURE_CUBE_MAP,y);let gA;if(UA){q&&QA&&I.texStorage2D(B.TEXTURE_CUBE_MAP,lA,PA,HA.width,HA.height);for(let $=0;$<6;$++){gA=cA[$].mipmaps;for(let GA=0;GA<gA.length;GA++){let OA=gA[GA];y.format!==Ng?NA!==null?q?tA&&I.compressedTexSubImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,GA,0,0,OA.width,OA.height,NA,OA.data):I.compressedTexImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,GA,PA,OA.width,OA.height,0,OA.data):console.warn("THREE.WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):q?tA&&I.texSubImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,GA,0,0,OA.width,OA.height,NA,nA,OA.data):I.texImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,GA,PA,OA.width,OA.height,0,NA,nA,OA.data)}}}else{if(gA=y.mipmaps,q&&QA){gA.length>0&&lA++;let $=qI(cA[0]);I.texStorage2D(B.TEXTURE_CUBE_MAP,lA,PA,$.width,$.height)}for(let $=0;$<6;$++)if(BA){q?tA&&I.texSubImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,0,0,0,cA[$].width,cA[$].height,NA,nA,cA[$].data):I.texImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,0,PA,cA[$].width,cA[$].height,0,NA,nA,cA[$].data);for(let GA=0;GA<gA.length;GA++){let GI=gA[GA].image[$].image;q?tA&&I.texSubImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,GA+1,0,0,GI.width,GI.height,NA,nA,GI.data):I.texImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,GA+1,PA,GI.width,GI.height,0,NA,nA,GI.data)}}else{q?tA&&I.texSubImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,0,0,0,NA,nA,cA[$]):I.texImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,0,PA,NA,nA,cA[$]);for(let GA=0;GA<gA.length;GA++){let OA=gA[GA];q?tA&&I.texSubImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,GA+1,0,0,NA,nA,OA.image[$]):I.texImage2D(B.TEXTURE_CUBE_MAP_POSITIVE_X+$,GA+1,PA,NA,nA,OA.image[$])}}}h(y)&&r(B.TEXTURE_CUBE_MAP),V.__version=AA.version,y.onUpdate&&y.onUpdate(y)}F.__version=y.version}function IA(F,y,x,z,AA,V){let RA=Q.convert(x.format,x.colorSpace),EA=Q.convert(x.type),KA=l(x.internalFormat,RA,EA,x.colorSpace),UA=g.get(y),BA=g.get(x);if(BA.__renderTarget=y,!UA.__hasExternalTextures){let cA=Math.max(1,y.width>>V),HA=Math.max(1,y.height>>V);AA===B.TEXTURE_3D||AA===B.TEXTURE_2D_ARRAY?I.texImage3D(AA,V,KA,cA,HA,y.depth,0,RA,EA,null):I.texImage2D(AA,V,KA,cA,HA,0,RA,EA,null)}I.bindFramebuffer(B.FRAMEBUFFER,F),kA(y)?E.framebufferTexture2DMultisampleEXT(B.FRAMEBUFFER,z,AA,BA.__webglTexture,0,NI(y)):(AA===B.TEXTURE_2D||AA>=B.TEXTURE_CUBE_MAP_POSITIVE_X&&AA<=B.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&B.framebufferTexture2D(B.FRAMEBUFFER,z,AA,BA.__webglTexture,V),I.bindFramebuffer(B.FRAMEBUFFER,null)}function sA(F,y,x){if(B.bindRenderbuffer(B.RENDERBUFFER,F),y.depthBuffer){let z=y.depthTexture,AA=z&&z.isDepthTexture?z.type:null,V=S(y.stencilBuffer,AA),RA=y.stencilBuffer?B.DEPTH_STENCIL_ATTACHMENT:B.DEPTH_ATTACHMENT,EA=NI(y);kA(y)?E.renderbufferStorageMultisampleEXT(B.RENDERBUFFER,EA,V,y.width,y.height):x?B.renderbufferStorageMultisample(B.RENDERBUFFER,EA,V,y.width,y.height):B.renderbufferStorage(B.RENDERBUFFER,V,y.width,y.height),B.framebufferRenderbuffer(B.FRAMEBUFFER,RA,B.RENDERBUFFER,F)}else{let z=y.textures;for(let AA=0;AA<z.length;AA++){let V=z[AA],RA=Q.convert(V.format,V.colorSpace),EA=Q.convert(V.type),KA=l(V.internalFormat,RA,EA,V.colorSpace),UA=NI(y);x&&kA(y)===!1?B.renderbufferStorageMultisample(B.RENDERBUFFER,UA,KA,y.width,y.height):kA(y)?E.renderbufferStorageMultisampleEXT(B.RENDERBUFFER,UA,KA,y.width,y.height):B.renderbufferStorage(B.RENDERBUFFER,KA,y.width,y.height)}}B.bindRenderbuffer(B.RENDERBUFFER,null)}function oA(F,y){if(y&&y.isWebGLCubeRenderTarget)throw new Error("Depth Texture with cube render targets is not supported");if(I.bindFramebuffer(B.FRAMEBUFFER,F),!(y.depthTexture&&y.depthTexture.isDepthTexture))throw new Error("renderTarget.depthTexture must be an instance of THREE.DepthTexture");let z=g.get(y.depthTexture);z.__renderTarget=y,(!z.__webglTexture||y.depthTexture.image.width!==y.width||y.depthTexture.image.height!==y.height)&&(y.depthTexture.image.width=y.width,y.depthTexture.image.height=y.height,y.depthTexture.needsUpdate=!0),X(y.depthTexture,0);let AA=z.__webglTexture,V=NI(y);if(y.depthTexture.format===tQ)kA(y)?E.framebufferTexture2DMultisampleEXT(B.FRAMEBUFFER,B.DEPTH_ATTACHMENT,B.TEXTURE_2D,AA,0,V):B.framebufferTexture2D(B.FRAMEBUFFER,B.DEPTH_ATTACHMENT,B.TEXTURE_2D,AA,0);else if(y.depthTexture.format===JQ)kA(y)?E.framebufferTexture2DMultisampleEXT(B.FRAMEBUFFER,B.DEPTH_STENCIL_ATTACHMENT,B.TEXTURE_2D,AA,0,V):B.framebufferTexture2D(B.FRAMEBUFFER,B.DEPTH_STENCIL_ATTACHMENT,B.TEXTURE_2D,AA,0);else throw new Error("Unknown depthTexture format")}function LA(F){let y=g.get(F),x=F.isWebGLCubeRenderTarget===!0;if(y.__boundDepthTexture!==F.depthTexture){let z=F.depthTexture;if(y.__depthDisposeCallback&&y.__depthDisposeCallback(),z){let AA=()=>{delete y.__boundDepthTexture,delete y.__depthDisposeCallback,z.removeEventListener("dispose",AA)};z.addEventListener("dispose",AA),y.__depthDisposeCallback=AA}y.__boundDepthTexture=z}if(F.depthTexture&&!y.__autoAllocateDepthBuffer){if(x)throw new Error("target.depthTexture not supported in Cube render targets");let z=F.texture.mipmaps;z&&z.length>0?oA(y.__webglFramebuffer[0],F):oA(y.__webglFramebuffer,F)}else if(x){y.__webglDepthbuffer=[];for(let z=0;z<6;z++)if(I.bindFramebuffer(B.FRAMEBUFFER,y.__webglFramebuffer[z]),y.__webglDepthbuffer[z]===void 0)y.__webglDepthbuffer[z]=B.createRenderbuffer(),sA(y.__webglDepthbuffer[z],F,!1);else{let AA=F.stencilBuffer?B.DEPTH_STENCIL_ATTACHMENT:B.DEPTH_ATTACHMENT,V=y.__webglDepthbuffer[z];B.bindRenderbuffer(B.RENDERBUFFER,V),B.framebufferRenderbuffer(B.FRAMEBUFFER,AA,B.RENDERBUFFER,V)}}else{let z=F.texture.mipmaps;if(z&&z.length>0?I.bindFramebuffer(B.FRAMEBUFFER,y.__webglFramebuffer[0]):I.bindFramebuffer(B.FRAMEBUFFER,y.__webglFramebuffer),y.__webglDepthbuffer===void 0)y.__webglDepthbuffer=B.createRenderbuffer(),sA(y.__webglDepthbuffer,F,!1);else{let AA=F.stencilBuffer?B.DEPTH_STENCIL_ATTACHMENT:B.DEPTH_ATTACHMENT,V=y.__webglDepthbuffer;B.bindRenderbuffer(B.RENDERBUFFER,V),B.framebufferRenderbuffer(B.FRAMEBUFFER,AA,B.RENDERBUFFER,V)}}I.bindFramebuffer(B.FRAMEBUFFER,null)}function nI(F,y,x){let z=g.get(F);y!==void 0&&IA(z.__webglFramebuffer,F,F.texture,B.COLOR_ATTACHMENT0,B.TEXTURE_2D,0),x!==void 0&&LA(F)}function R(F){let y=F.texture,x=g.get(F),z=g.get(y);F.addEventListener("dispose",p);let AA=F.textures,V=F.isWebGLCubeRenderTarget===!0,RA=AA.length>1;if(RA||(z.__webglTexture===void 0&&(z.__webglTexture=B.createTexture()),z.__version=y.version,i.memory.textures++),V){x.__webglFramebuffer=[];for(let EA=0;EA<6;EA++)if(y.mipmaps&&y.mipmaps.length>0){x.__webglFramebuffer[EA]=[];for(let KA=0;KA<y.mipmaps.length;KA++)x.__webglFramebuffer[EA][KA]=B.createFramebuffer()}else x.__webglFramebuffer[EA]=B.createFramebuffer()}else{if(y.mipmaps&&y.mipmaps.length>0){x.__webglFramebuffer=[];for(let EA=0;EA<y.mipmaps.length;EA++)x.__webglFramebuffer[EA]=B.createFramebuffer()}else x.__webglFramebuffer=B.createFramebuffer();if(RA)for(let EA=0,KA=AA.length;EA<KA;EA++){let UA=g.get(AA[EA]);UA.__webglTexture===void 0&&(UA.__webglTexture=B.createTexture(),i.memory.textures++)}if(F.samples>0&&kA(F)===!1){x.__webglMultisampledFramebuffer=B.createFramebuffer(),x.__webglColorRenderbuffer=[],I.bindFramebuffer(B.FRAMEBUFFER,x.__webglMultisampledFramebuffer);for(let EA=0;EA<AA.length;EA++){let KA=AA[EA];x.__webglColorRenderbuffer[EA]=B.createRenderbuffer(),B.bindRenderbuffer(B.RENDERBUFFER,x.__webglColorRenderbuffer[EA]);let UA=Q.convert(KA.format,KA.colorSpace),BA=Q.convert(KA.type),cA=l(KA.internalFormat,UA,BA,KA.colorSpace,F.isXRRenderTarget===!0),HA=NI(F);B.renderbufferStorageMultisample(B.RENDERBUFFER,HA,cA,F.width,F.height),B.framebufferRenderbuffer(B.FRAMEBUFFER,B.COLOR_ATTACHMENT0+EA,B.RENDERBUFFER,x.__webglColorRenderbuffer[EA])}B.bindRenderbuffer(B.RENDERBUFFER,null),F.depthBuffer&&(x.__webglDepthRenderbuffer=B.createRenderbuffer(),sA(x.__webglDepthRenderbuffer,F,!0)),I.bindFramebuffer(B.FRAMEBUFFER,null)}}if(V){I.bindTexture(B.TEXTURE_CUBE_MAP,z.__webglTexture),XA(B.TEXTURE_CUBE_MAP,y);for(let EA=0;EA<6;EA++)if(y.mipmaps&&y.mipmaps.length>0)for(let KA=0;KA<y.mipmaps.length;KA++)IA(x.__webglFramebuffer[EA][KA],F,y,B.COLOR_ATTACHMENT0,B.TEXTURE_CUBE_MAP_POSITIVE_X+EA,KA);else IA(x.__webglFramebuffer[EA],F,y,B.COLOR_ATTACHMENT0,B.TEXTURE_CUBE_MAP_POSITIVE_X+EA,0);h(y)&&r(B.TEXTURE_CUBE_MAP),I.unbindTexture()}else if(RA){for(let EA=0,KA=AA.length;EA<KA;EA++){let UA=AA[EA],BA=g.get(UA),cA=B.TEXTURE_2D;(F.isWebGL3DRenderTarget||F.isWebGLArrayRenderTarget)&&(cA=F.isWebGL3DRenderTarget?B.TEXTURE_3D:B.TEXTURE_2D_ARRAY),I.bindTexture(cA,BA.__webglTexture),XA(cA,UA),IA(x.__webglFramebuffer,F,UA,B.COLOR_ATTACHMENT0+EA,cA,0),h(UA)&&r(cA)}I.unbindTexture()}else{let EA=B.TEXTURE_2D;if((F.isWebGL3DRenderTarget||F.isWebGLArrayRenderTarget)&&(EA=F.isWebGL3DRenderTarget?B.TEXTURE_3D:B.TEXTURE_2D_ARRAY),I.bindTexture(EA,z.__webglTexture),XA(EA,y),y.mipmaps&&y.mipmaps.length>0)for(let KA=0;KA<y.mipmaps.length;KA++)IA(x.__webglFramebuffer[KA],F,y,B.COLOR_ATTACHMENT0,EA,KA);else IA(x.__webglFramebuffer,F,y,B.COLOR_ATTACHMENT0,EA,0);h(y)&&r(EA),I.unbindTexture()}F.depthBuffer&&LA(F)}function $A(F){let y=F.textures;for(let x=0,z=y.length;x<z;x++){let AA=y[x];if(h(AA)){let V=k(F),RA=g.get(AA).__webglTexture;I.bindTexture(V,RA),r(V),I.unbindTexture()}}}let TA=[],pA=[];function DA(F){if(F.samples>0){if(kA(F)===!1){let y=F.textures,x=F.width,z=F.height,AA=B.COLOR_BUFFER_BIT,V=F.stencilBuffer?B.DEPTH_STENCIL_ATTACHMENT:B.DEPTH_ATTACHMENT,RA=g.get(F),EA=y.length>1;if(EA)for(let UA=0;UA<y.length;UA++)I.bindFramebuffer(B.FRAMEBUFFER,RA.__webglMultisampledFramebuffer),B.framebufferRenderbuffer(B.FRAMEBUFFER,B.COLOR_ATTACHMENT0+UA,B.RENDERBUFFER,null),I.bindFramebuffer(B.FRAMEBUFFER,RA.__webglFramebuffer),B.framebufferTexture2D(B.DRAW_FRAMEBUFFER,B.COLOR_ATTACHMENT0+UA,B.TEXTURE_2D,null,0);I.bindFramebuffer(B.READ_FRAMEBUFFER,RA.__webglMultisampledFramebuffer);let KA=F.texture.mipmaps;KA&&KA.length>0?I.bindFramebuffer(B.DRAW_FRAMEBUFFER,RA.__webglFramebuffer[0]):I.bindFramebuffer(B.DRAW_FRAMEBUFFER,RA.__webglFramebuffer);for(let UA=0;UA<y.length;UA++){if(F.resolveDepthBuffer&&(F.depthBuffer&&(AA|=B.DEPTH_BUFFER_BIT),F.stencilBuffer&&F.resolveStencilBuffer&&(AA|=B.STENCIL_BUFFER_BIT)),EA){B.framebufferRenderbuffer(B.READ_FRAMEBUFFER,B.COLOR_ATTACHMENT0,B.RENDERBUFFER,RA.__webglColorRenderbuffer[UA]);let BA=g.get(y[UA]).__webglTexture;B.framebufferTexture2D(B.DRAW_FRAMEBUFFER,B.COLOR_ATTACHMENT0,B.TEXTURE_2D,BA,0)}B.blitFramebuffer(0,0,x,z,0,0,x,z,AA,B.NEAREST),o===!0&&(TA.length=0,pA.length=0,TA.push(B.COLOR_ATTACHMENT0+UA),F.depthBuffer&&F.resolveDepthBuffer===!1&&(TA.push(V),pA.push(V),B.invalidateFramebuffer(B.DRAW_FRAMEBUFFER,pA)),B.invalidateFramebuffer(B.READ_FRAMEBUFFER,TA))}if(I.bindFramebuffer(B.READ_FRAMEBUFFER,null),I.bindFramebuffer(B.DRAW_FRAMEBUFFER,null),EA)for(let UA=0;UA<y.length;UA++){I.bindFramebuffer(B.FRAMEBUFFER,RA.__webglMultisampledFramebuffer),B.framebufferRenderbuffer(B.FRAMEBUFFER,B.COLOR_ATTACHMENT0+UA,B.RENDERBUFFER,RA.__webglColorRenderbuffer[UA]);let BA=g.get(y[UA]).__webglTexture;I.bindFramebuffer(B.FRAMEBUFFER,RA.__webglFramebuffer),B.framebufferTexture2D(B.DRAW_FRAMEBUFFER,B.COLOR_ATTACHMENT0+UA,B.TEXTURE_2D,BA,0)}I.bindFramebuffer(B.DRAW_FRAMEBUFFER,RA.__webglMultisampledFramebuffer)}else if(F.depthBuffer&&F.resolveDepthBuffer===!1&&o){let y=F.stencilBuffer?B.DEPTH_STENCIL_ATTACHMENT:B.DEPTH_ATTACHMENT;B.invalidateFramebuffer(B.DRAW_FRAMEBUFFER,[y])}}}function NI(F){return Math.min(C.maxSamples,F.samples)}function kA(F){let y=g.get(F);return F.samples>0&&A.has("WEBGL_multisampled_render_to_texture")===!0&&y.__useRenderToTexture!==!1}function jA(F){let y=i.render.frame;e.get(F)!==y&&(e.set(F,y),F.update())}function jI(F,y){let x=F.colorSpace,z=F.format,AA=F.type;return F.isCompressedTexture===!0||F.isVideoTexture===!0||x!==Cg&&x!==LC&&(QI.getTransfer(x)===rI?(z!==Ng||AA!==zg)&&console.warn("THREE.WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):console.error("THREE.WebGLTextures: Unsupported texture color space:",x)),y}function qI(F){return typeof HTMLImageElement<"u"&&F instanceof HTMLImageElement?(t.width=F.naturalWidth||F.width,t.height=F.naturalHeight||F.height):typeof VideoFrame<"u"&&F instanceof VideoFrame?(t.width=F.displayWidth,t.height=F.displayHeight):(t.width=F.width,t.height=F.height),t}this.allocateTextureUnit=O,this.resetTextureUnits=m,this.setTexture2D=X,this.setTexture2DArray=j,this.setTexture3D=iA,this.setTextureCube=P,this.rebindTextures=nI,this.setupRenderTarget=R,this.updateRenderTargetMipmap=$A,this.updateMultisampleRenderTarget=DA,this.setupDepthRenderbuffer=LA,this.setupFrameBufferTexture=IA,this.useMultisampledRTT=kA}function KG(B,A){function I(g,C=LC){let Q,i=QI.getTransfer(C);if(g===zg)return B.UNSIGNED_BYTE;if(g===Kt)return B.UNSIGNED_SHORT_4_4_4_4;if(g===Ut)return B.UNSIGNED_SHORT_5_5_5_1;if(g===Ws)return B.UNSIGNED_INT_5_9_9_9_REV;if(g===js)return B.UNSIGNED_INT_10F_11F_11F_REV;if(g===vs)return B.BYTE;if(g===Ps)return B.SHORT;if(g===UQ)return B.UNSIGNED_SHORT;if(g===Mt)return B.INT;if(g===eC)return B.UNSIGNED_INT;if(g===qg)return B.FLOAT;if(g===NQ)return B.HALF_FLOAT;if(g===Vs)return B.ALPHA;if(g===Xs)return B.RGB;if(g===Ng)return B.RGBA;if(g===tQ)return B.DEPTH_COMPONENT;if(g===JQ)return B.DEPTH_STENCIL;if(g===Nt)return B.RED;if(g===Ft)return B.RED_INTEGER;if(g===zs)return B.RG;if(g===Jt)return B.RG_INTEGER;if(g===pt)return B.RGBA_INTEGER;if(g===aE||g===nE||g===DE||g===rE)if(i===rI)if(Q=A.get("WEBGL_compressed_texture_s3tc_srgb"),Q!==null){if(g===aE)return Q.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(g===nE)return Q.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(g===DE)return Q.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(g===rE)return Q.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(Q=A.get("WEBGL_compressed_texture_s3tc"),Q!==null){if(g===aE)return Q.COMPRESSED_RGB_S3TC_DXT1_EXT;if(g===nE)return Q.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(g===DE)return Q.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(g===rE)return Q.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(g===Rt||g===dt||g===ut||g===ft)if(Q=A.get("WEBGL_compressed_texture_pvrtc"),Q!==null){if(g===Rt)return Q.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(g===dt)return Q.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(g===ut)return Q.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(g===ft)return Q.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(g===Yt||g===qt||g===Lt)if(Q=A.get("WEBGL_compressed_texture_etc"),Q!==null){if(g===Yt||g===qt)return i===rI?Q.COMPRESSED_SRGB8_ETC2:Q.COMPRESSED_RGB8_ETC2;if(g===Lt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:Q.COMPRESSED_RGBA8_ETC2_EAC}else return null;if(g===mt||g===Ht||g===Tt||g===xt||g===bt||g===Ot||g===_t||g===Zt||g===vt||g===Pt||g===Wt||g===jt||g===Vt||g===Xt)if(Q=A.get("WEBGL_compressed_texture_astc"),Q!==null){if(g===mt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:Q.COMPRESSED_RGBA_ASTC_4x4_KHR;if(g===Ht)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:Q.COMPRESSED_RGBA_ASTC_5x4_KHR;if(g===Tt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:Q.COMPRESSED_RGBA_ASTC_5x5_KHR;if(g===xt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:Q.COMPRESSED_RGBA_ASTC_6x5_KHR;if(g===bt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:Q.COMPRESSED_RGBA_ASTC_6x6_KHR;if(g===Ot)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:Q.COMPRESSED_RGBA_ASTC_8x5_KHR;if(g===_t)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:Q.COMPRESSED_RGBA_ASTC_8x6_KHR;if(g===Zt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:Q.COMPRESSED_RGBA_ASTC_8x8_KHR;if(g===vt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:Q.COMPRESSED_RGBA_ASTC_10x5_KHR;if(g===Pt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:Q.COMPRESSED_RGBA_ASTC_10x6_KHR;if(g===Wt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:Q.COMPRESSED_RGBA_ASTC_10x8_KHR;if(g===jt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:Q.COMPRESSED_RGBA_ASTC_10x10_KHR;if(g===Vt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:Q.COMPRESSED_RGBA_ASTC_12x10_KHR;if(g===Xt)return i===rI?Q.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:Q.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(g===zt||g===$t||g===Ae)if(Q=A.get("EXT_texture_compression_bptc"),Q!==null){if(g===zt)return i===rI?Q.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:Q.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(g===$t)return Q.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(g===Ae)return Q.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(g===Ie||g===ge||g===Ce||g===Be)if(Q=A.get("EXT_texture_compression_rgtc"),Q!==null){if(g===Ie)return Q.COMPRESSED_RED_RGTC1_EXT;if(g===ge)return Q.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(g===Ce)return Q.COMPRESSED_RED_GREEN_RGTC2_EXT;if(g===Be)return Q.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return g===FQ?B.UNSIGNED_INT_24_8:B[g]!==void 0?B[g]:null}return{convert:I}}var UG=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,NG=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,ya=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(A,I){if(this.texture===null){let g=new zi(A.texture);(A.depthNear!==I.depthNear||A.depthFar!==I.depthFar)&&(this.depthNear=A.depthNear,this.depthFar=A.depthFar),this.texture=g}}getMesh(A){if(this.texture!==null&&this.mesh===null){let I=A.cameras[0].viewport,g=new Ug({vertexShader:UG,fragmentShader:NG,uniforms:{depthColor:{value:this.texture},depthWidth:{value:I.z},depthHeight:{value:I.w}}});this.mesh=new OI(new XC(20,20),g)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},Ga=class extends BC{constructor(A,I){super();let g=this,C=null,Q=1,i=null,E="local-floor",o=1,t=null,e=null,s=null,a=null,n=null,c=null,w=typeof XRWebGLBinding<"u",h=new ya,r={},k=I.getContextAttributes(),l=null,S=null,U=[],N=[],p=new WA,d=null,M=new $I;M.viewport=new tI;let G=new $I;G.viewport=new tI;let u=[M,G],m=new at,O=null,v=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(b){let W=U[b];return W===void 0&&(W=new nQ,U[b]=W),W.getTargetRaySpace()},this.getControllerGrip=function(b){let W=U[b];return W===void 0&&(W=new nQ,U[b]=W),W.getGripSpace()},this.getHand=function(b){let W=U[b];return W===void 0&&(W=new nQ,U[b]=W),W.getHandSpace()};function X(b){let W=N.indexOf(b.inputSource);if(W===-1)return;let IA=U[W];IA!==void 0&&(IA.update(b.inputSource,b.frame,t||i),IA.dispatchEvent({type:b.type,data:b.inputSource}))}function j(){C.removeEventListener("select",X),C.removeEventListener("selectstart",X),C.removeEventListener("selectend",X),C.removeEventListener("squeeze",X),C.removeEventListener("squeezestart",X),C.removeEventListener("squeezeend",X),C.removeEventListener("end",j),C.removeEventListener("inputsourceschange",iA);for(let b=0;b<U.length;b++){let W=N[b];W!==null&&(N[b]=null,U[b].disconnect(W))}O=null,v=null,h.reset();for(let b in r)delete r[b];A.setRenderTarget(l),n=null,a=null,s=null,C=null,S=null,MA.stop(),g.isPresenting=!1,A.setPixelRatio(d),A.setSize(p.width,p.height,!1),g.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(b){Q=b,g.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(b){E=b,g.isPresenting===!0&&console.warn("THREE.WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return t||i},this.setReferenceSpace=function(b){t=b},this.getBaseLayer=function(){return a!==null?a:n},this.getBinding=function(){return s===null&&w&&(s=new XRWebGLBinding(C,I)),s},this.getFrame=function(){return c},this.getSession=function(){return C},this.setSession=async function(b){if(C=b,C!==null){if(l=A.getRenderTarget(),C.addEventListener("select",X),C.addEventListener("selectstart",X),C.addEventListener("selectend",X),C.addEventListener("squeeze",X),C.addEventListener("squeezestart",X),C.addEventListener("squeezeend",X),C.addEventListener("end",j),C.addEventListener("inputsourceschange",iA),k.xrCompatible!==!0&&await I.makeXRCompatible(),d=A.getPixelRatio(),A.getSize(p),w&&"createProjectionLayer"in XRWebGLBinding.prototype){let IA=null,sA=null,oA=null;k.depth&&(oA=k.stencil?I.DEPTH24_STENCIL8:I.DEPTH_COMPONENT24,IA=k.stencil?JQ:tQ,sA=k.stencil?FQ:eC);let LA={colorFormat:I.RGBA8,depthFormat:oA,scaleFactor:Q};s=this.getBinding(),a=s.createProjectionLayer(LA),C.updateRenderState({layers:[a]}),A.setPixelRatio(1),A.setSize(a.textureWidth,a.textureHeight,!1),S=new fg(a.textureWidth,a.textureHeight,{format:Ng,type:zg,depthTexture:new KB(a.textureWidth,a.textureHeight,sA,void 0,void 0,void 0,void 0,void 0,void 0,IA),stencilBuffer:k.stencil,colorSpace:A.outputColorSpace,samples:k.antialias?4:0,resolveDepthBuffer:a.ignoreDepthValues===!1,resolveStencilBuffer:a.ignoreDepthValues===!1})}else{let IA={antialias:k.antialias,alpha:!0,depth:k.depth,stencil:k.stencil,framebufferScaleFactor:Q};n=new XRWebGLLayer(C,I,IA),C.updateRenderState({baseLayer:n}),A.setPixelRatio(1),A.setSize(n.framebufferWidth,n.framebufferHeight,!1),S=new fg(n.framebufferWidth,n.framebufferHeight,{format:Ng,type:zg,colorSpace:A.outputColorSpace,stencilBuffer:k.stencil,resolveDepthBuffer:n.ignoreDepthValues===!1,resolveStencilBuffer:n.ignoreDepthValues===!1})}S.isXRRenderTarget=!0,this.setFoveation(o),t=null,i=await C.requestReferenceSpace(E),MA.setContext(C),MA.start(),g.isPresenting=!0,g.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(C!==null)return C.environmentBlendMode},this.getDepthTexture=function(){return h.getDepthTexture()};function iA(b){for(let W=0;W<b.removed.length;W++){let IA=b.removed[W],sA=N.indexOf(IA);sA>=0&&(N[sA]=null,U[sA].disconnect(IA))}for(let W=0;W<b.added.length;W++){let IA=b.added[W],sA=N.indexOf(IA);if(sA===-1){for(let LA=0;LA<U.length;LA++)if(LA>=N.length){N.push(IA),sA=LA;break}else if(N[LA]===null){N[LA]=IA,sA=LA;break}if(sA===-1)break}let oA=U[sA];oA&&oA.connect(IA)}}let P=new f,eA=new f;function wA(b,W,IA){P.setFromMatrixPosition(W.matrixWorld),eA.setFromMatrixPosition(IA.matrixWorld);let sA=P.distanceTo(eA),oA=W.projectionMatrix.elements,LA=IA.projectionMatrix.elements,nI=oA[14]/(oA[10]-1),R=oA[14]/(oA[10]+1),$A=(oA[9]+1)/oA[5],TA=(oA[9]-1)/oA[5],pA=(oA[8]-1)/oA[0],DA=(LA[8]+1)/LA[0],NI=nI*pA,kA=nI*DA,jA=sA/(-pA+DA),jI=jA*-pA;if(W.matrixWorld.decompose(b.position,b.quaternion,b.scale),b.translateX(jI),b.translateZ(jA),b.matrixWorld.compose(b.position,b.quaternion,b.scale),b.matrixWorldInverse.copy(b.matrixWorld).invert(),oA[10]===-1)b.projectionMatrix.copy(W.projectionMatrix),b.projectionMatrixInverse.copy(W.projectionMatrixInverse);else{let qI=nI+jA,F=R+jA,y=NI-jI,x=kA+(sA-jI),z=$A*R/F*qI,AA=TA*R/F*qI;b.projectionMatrix.makePerspective(y,x,z,AA,qI,F),b.projectionMatrixInverse.copy(b.projectionMatrix).invert()}}function FA(b,W){W===null?b.matrixWorld.copy(b.matrix):b.matrixWorld.multiplyMatrices(W.matrixWorld,b.matrix),b.matrixWorldInverse.copy(b.matrixWorld).invert()}this.updateCamera=function(b){if(C===null)return;let W=b.near,IA=b.far;h.texture!==null&&(h.depthNear>0&&(W=h.depthNear),h.depthFar>0&&(IA=h.depthFar)),m.near=G.near=M.near=W,m.far=G.far=M.far=IA,(O!==m.near||v!==m.far)&&(C.updateRenderState({depthNear:m.near,depthFar:m.far}),O=m.near,v=m.far),m.layers.mask=b.layers.mask|6,M.layers.mask=m.layers.mask&3,G.layers.mask=m.layers.mask&5;let sA=b.parent,oA=m.cameras;FA(m,sA);for(let LA=0;LA<oA.length;LA++)FA(oA[LA],sA);oA.length===2?wA(m,M,G):m.projectionMatrix.copy(M.projectionMatrix),XA(b,m,sA)};function XA(b,W,IA){IA===null?b.matrix.copy(W.matrixWorld):(b.matrix.copy(IA.matrixWorld),b.matrix.invert(),b.matrix.multiply(W.matrixWorld)),b.matrix.decompose(b.position,b.quaternion,b.scale),b.updateMatrixWorld(!0),b.projectionMatrix.copy(W.projectionMatrix),b.projectionMatrixInverse.copy(W.projectionMatrixInverse),b.isPerspectiveCamera&&(b.fov=lB*2*Math.atan(1/b.projectionMatrix.elements[5]),b.zoom=1)}this.getCamera=function(){return m},this.getFoveation=function(){if(!(a===null&&n===null))return o},this.setFoveation=function(b){o=b,a!==null&&(a.fixedFoveation=b),n!==null&&n.fixedFoveation!==void 0&&(n.fixedFoveation=b)},this.hasDepthSensing=function(){return h.texture!==null},this.getDepthSensingMesh=function(){return h.getMesh(m)},this.getCameraTexture=function(b){return r[b]};let hA=null;function JA(b,W){if(e=W.getViewerPose(t||i),c=W,e!==null){let IA=e.views;n!==null&&(A.setRenderTargetFramebuffer(S,n.framebuffer),A.setRenderTarget(S));let sA=!1;IA.length!==m.cameras.length&&(m.cameras.length=0,sA=!0);for(let R=0;R<IA.length;R++){let $A=IA[R],TA=null;if(n!==null)TA=n.getViewport($A);else{let DA=s.getViewSubImage(a,$A);TA=DA.viewport,R===0&&(A.setRenderTargetTextures(S,DA.colorTexture,DA.depthStencilTexture),A.setRenderTarget(S))}let pA=u[R];pA===void 0&&(pA=new $I,pA.layers.enable(R),pA.viewport=new tI,u[R]=pA),pA.matrix.fromArray($A.transform.matrix),pA.matrix.decompose(pA.position,pA.quaternion,pA.scale),pA.projectionMatrix.fromArray($A.projectionMatrix),pA.projectionMatrixInverse.copy(pA.projectionMatrix).invert(),pA.viewport.set(TA.x,TA.y,TA.width,TA.height),R===0&&(m.matrix.copy(pA.matrix),m.matrix.decompose(m.position,m.quaternion,m.scale)),sA===!0&&m.cameras.push(pA)}let oA=C.enabledFeatures;if(oA&&oA.includes("depth-sensing")&&C.depthUsage=="gpu-optimized"&&w){s=g.getBinding();let R=s.getDepthInformation(IA[0]);R&&R.isValid&&R.texture&&h.init(R,C.renderState)}if(oA&&oA.includes("camera-access")&&w){A.state.unbindTexture(),s=g.getBinding();for(let R=0;R<IA.length;R++){let $A=IA[R].camera;if($A){let TA=r[$A];TA||(TA=new zi,r[$A]=TA);let pA=s.getCameraImage($A);TA.sourceTexture=pA}}}}for(let IA=0;IA<U.length;IA++){let sA=N[IA],oA=U[IA];sA!==null&&oA!==void 0&&oA.update(sA,W,t||i)}hA&&hA(b,W),W.detectedPlanes&&g.dispatchEvent({type:"planesdetected",data:W}),c=null}let MA=new Qh;MA.setAnimationLoop(JA),this.setAnimationLoop=function(b){hA=b},this.dispose=function(){}}},uB=new rg,FG=new YA;function JG(B,A){function I(h,r){h.matrixAutoUpdate===!0&&h.updateMatrix(),r.value.copy(h.matrix)}function g(h,r){r.color.getRGB(h.fogColor.value,Qa(B)),r.isFog?(h.fogNear.value=r.near,h.fogFar.value=r.far):r.isFogExp2&&(h.fogDensity.value=r.density)}function C(h,r,k,l,S){r.isMeshBasicMaterial||r.isMeshLambertMaterial?Q(h,r):r.isMeshToonMaterial?(Q(h,r),s(h,r)):r.isMeshPhongMaterial?(Q(h,r),e(h,r)):r.isMeshStandardMaterial?(Q(h,r),a(h,r),r.isMeshPhysicalMaterial&&n(h,r,S)):r.isMeshMatcapMaterial?(Q(h,r),c(h,r)):r.isMeshDepthMaterial?Q(h,r):r.isMeshDistanceMaterial?(Q(h,r),w(h,r)):r.isMeshNormalMaterial?Q(h,r):r.isLineBasicMaterial?(i(h,r),r.isLineDashedMaterial&&E(h,r)):r.isPointsMaterial?o(h,r,k,l):r.isSpriteMaterial?t(h,r):r.isShadowMaterial?(h.color.value.copy(r.color),h.opacity.value=r.opacity):r.isShaderMaterial&&(r.uniformsNeedUpdate=!1)}function Q(h,r){h.opacity.value=r.opacity,r.color&&h.diffuse.value.copy(r.color),r.emissive&&h.emissive.value.copy(r.emissive).multiplyScalar(r.emissiveIntensity),r.map&&(h.map.value=r.map,I(r.map,h.mapTransform)),r.alphaMap&&(h.alphaMap.value=r.alphaMap,I(r.alphaMap,h.alphaMapTransform)),r.bumpMap&&(h.bumpMap.value=r.bumpMap,I(r.bumpMap,h.bumpMapTransform),h.bumpScale.value=r.bumpScale,r.side===ag&&(h.bumpScale.value*=-1)),r.normalMap&&(h.normalMap.value=r.normalMap,I(r.normalMap,h.normalMapTransform),h.normalScale.value.copy(r.normalScale),r.side===ag&&h.normalScale.value.negate()),r.displacementMap&&(h.displacementMap.value=r.displacementMap,I(r.displacementMap,h.displacementMapTransform),h.displacementScale.value=r.displacementScale,h.displacementBias.value=r.displacementBias),r.emissiveMap&&(h.emissiveMap.value=r.emissiveMap,I(r.emissiveMap,h.emissiveMapTransform)),r.specularMap&&(h.specularMap.value=r.specularMap,I(r.specularMap,h.specularMapTransform)),r.alphaTest>0&&(h.alphaTest.value=r.alphaTest);let k=A.get(r),l=k.envMap,S=k.envMapRotation;l&&(h.envMap.value=l,uB.copy(S),uB.x*=-1,uB.y*=-1,uB.z*=-1,l.isCubeTexture&&l.isRenderTargetTexture===!1&&(uB.y*=-1,uB.z*=-1),h.envMapRotation.value.setFromMatrix4(FG.makeRotationFromEuler(uB)),h.flipEnvMap.value=l.isCubeTexture&&l.isRenderTargetTexture===!1?-1:1,h.reflectivity.value=r.reflectivity,h.ior.value=r.ior,h.refractionRatio.value=r.refractionRatio),r.lightMap&&(h.lightMap.value=r.lightMap,h.lightMapIntensity.value=r.lightMapIntensity,I(r.lightMap,h.lightMapTransform)),r.aoMap&&(h.aoMap.value=r.aoMap,h.aoMapIntensity.value=r.aoMapIntensity,I(r.aoMap,h.aoMapTransform))}function i(h,r){h.diffuse.value.copy(r.color),h.opacity.value=r.opacity,r.map&&(h.map.value=r.map,I(r.map,h.mapTransform))}function E(h,r){h.dashSize.value=r.dashSize,h.totalSize.value=r.dashSize+r.gapSize,h.scale.value=r.scale}function o(h,r,k,l){h.diffuse.value.copy(r.color),h.opacity.value=r.opacity,h.size.value=r.size*k,h.scale.value=l*.5,r.map&&(h.map.value=r.map,I(r.map,h.uvTransform)),r.alphaMap&&(h.alphaMap.value=r.alphaMap,I(r.alphaMap,h.alphaMapTransform)),r.alphaTest>0&&(h.alphaTest.value=r.alphaTest)}function t(h,r){h.diffuse.value.copy(r.color),h.opacity.value=r.opacity,h.rotation.value=r.rotation,r.map&&(h.map.value=r.map,I(r.map,h.mapTransform)),r.alphaMap&&(h.alphaMap.value=r.alphaMap,I(r.alphaMap,h.alphaMapTransform)),r.alphaTest>0&&(h.alphaTest.value=r.alphaTest)}function e(h,r){h.specular.value.copy(r.specular),h.shininess.value=Math.max(r.shininess,1e-4)}function s(h,r){r.gradientMap&&(h.gradientMap.value=r.gradientMap)}function a(h,r){h.metalness.value=r.metalness,r.metalnessMap&&(h.metalnessMap.value=r.metalnessMap,I(r.metalnessMap,h.metalnessMapTransform)),h.roughness.value=r.roughness,r.roughnessMap&&(h.roughnessMap.value=r.roughnessMap,I(r.roughnessMap,h.roughnessMapTransform)),r.envMap&&(h.envMapIntensity.value=r.envMapIntensity)}function n(h,r,k){h.ior.value=r.ior,r.sheen>0&&(h.sheenColor.value.copy(r.sheenColor).multiplyScalar(r.sheen),h.sheenRoughness.value=r.sheenRoughness,r.sheenColorMap&&(h.sheenColorMap.value=r.sheenColorMap,I(r.sheenColorMap,h.sheenColorMapTransform)),r.sheenRoughnessMap&&(h.sheenRoughnessMap.value=r.sheenRoughnessMap,I(r.sheenRoughnessMap,h.sheenRoughnessMapTransform))),r.clearcoat>0&&(h.clearcoat.value=r.clearcoat,h.clearcoatRoughness.value=r.clearcoatRoughness,r.clearcoatMap&&(h.clearcoatMap.value=r.clearcoatMap,I(r.clearcoatMap,h.clearcoatMapTransform)),r.clearcoatRoughnessMap&&(h.clearcoatRoughnessMap.value=r.clearcoatRoughnessMap,I(r.clearcoatRoughnessMap,h.clearcoatRoughnessMapTransform)),r.clearcoatNormalMap&&(h.clearcoatNormalMap.value=r.clearcoatNormalMap,I(r.clearcoatNormalMap,h.clearcoatNormalMapTransform),h.clearcoatNormalScale.value.copy(r.clearcoatNormalScale),r.side===ag&&h.clearcoatNormalScale.value.negate())),r.dispersion>0&&(h.dispersion.value=r.dispersion),r.iridescence>0&&(h.iridescence.value=r.iridescence,h.iridescenceIOR.value=r.iridescenceIOR,h.iridescenceThicknessMinimum.value=r.iridescenceThicknessRange[0],h.iridescenceThicknessMaximum.value=r.iridescenceThicknessRange[1],r.iridescenceMap&&(h.iridescenceMap.value=r.iridescenceMap,I(r.iridescenceMap,h.iridescenceMapTransform)),r.iridescenceThicknessMap&&(h.iridescenceThicknessMap.value=r.iridescenceThicknessMap,I(r.iridescenceThicknessMap,h.iridescenceThicknessMapTransform))),r.transmission>0&&(h.transmission.value=r.transmission,h.transmissionSamplerMap.value=k.texture,h.transmissionSamplerSize.value.set(k.width,k.height),r.transmissionMap&&(h.transmissionMap.value=r.transmissionMap,I(r.transmissionMap,h.transmissionMapTransform)),h.thickness.value=r.thickness,r.thicknessMap&&(h.thicknessMap.value=r.thicknessMap,I(r.thicknessMap,h.thicknessMapTransform)),h.attenuationDistance.value=r.attenuationDistance,h.attenuationColor.value.copy(r.attenuationColor)),r.anisotropy>0&&(h.anisotropyVector.value.set(r.anisotropy*Math.cos(r.anisotropyRotation),r.anisotropy*Math.sin(r.anisotropyRotation)),r.anisotropyMap&&(h.anisotropyMap.value=r.anisotropyMap,I(r.anisotropyMap,h.anisotropyMapTransform))),h.specularIntensity.value=r.specularIntensity,h.specularColor.value.copy(r.specularColor),r.specularColorMap&&(h.specularColorMap.value=r.specularColorMap,I(r.specularColorMap,h.specularColorMapTransform)),r.specularIntensityMap&&(h.specularIntensityMap.value=r.specularIntensityMap,I(r.specularIntensityMap,h.specularIntensityMapTransform))}function c(h,r){r.matcap&&(h.matcap.value=r.matcap)}function w(h,r){let k=A.get(r).light;h.referencePosition.value.setFromMatrixPosition(k.matrixWorld),h.nearDistance.value=k.shadow.camera.near,h.farDistance.value=k.shadow.camera.far}return{refreshFogUniforms:g,refreshMaterialUniforms:C}}function pG(B,A,I,g){let C={},Q={},i=[],E=B.getParameter(B.MAX_UNIFORM_BUFFER_BINDINGS);function o(k,l){let S=l.program;g.uniformBlockBinding(k,S)}function t(k,l){let S=C[k.id];S===void 0&&(c(k),S=e(k),C[k.id]=S,k.addEventListener("dispose",h));let U=l.program;g.updateUBOMapping(k,U);let N=A.render.frame;Q[k.id]!==N&&(a(k),Q[k.id]=N)}function e(k){let l=s();k.__bindingPointIndex=l;let S=B.createBuffer(),U=k.__size,N=k.usage;return B.bindBuffer(B.UNIFORM_BUFFER,S),B.bufferData(B.UNIFORM_BUFFER,U,N),B.bindBuffer(B.UNIFORM_BUFFER,null),B.bindBufferBase(B.UNIFORM_BUFFER,l,S),S}function s(){for(let k=0;k<E;k++)if(i.indexOf(k)===-1)return i.push(k),k;return console.error("THREE.WebGLRenderer: Maximum number of simultaneously usable uniforms groups reached."),0}function a(k){let l=C[k.id],S=k.uniforms,U=k.__cache;B.bindBuffer(B.UNIFORM_BUFFER,l);for(let N=0,p=S.length;N<p;N++){let d=Array.isArray(S[N])?S[N]:[S[N]];for(let M=0,G=d.length;M<G;M++){let u=d[M];if(n(u,N,M,U)===!0){let m=u.__offset,O=Array.isArray(u.value)?u.value:[u.value],v=0;for(let X=0;X<O.length;X++){let j=O[X],iA=w(j);typeof j=="number"||typeof j=="boolean"?(u.__data[0]=j,B.bufferSubData(B.UNIFORM_BUFFER,m+v,u.__data)):j.isMatrix3?(u.__data[0]=j.elements[0],u.__data[1]=j.elements[1],u.__data[2]=j.elements[2],u.__data[3]=0,u.__data[4]=j.elements[3],u.__data[5]=j.elements[4],u.__data[6]=j.elements[5],u.__data[7]=0,u.__data[8]=j.elements[6],u.__data[9]=j.elements[7],u.__data[10]=j.elements[8],u.__data[11]=0):(j.toArray(u.__data,v),v+=iA.storage/Float32Array.BYTES_PER_ELEMENT)}B.bufferSubData(B.UNIFORM_BUFFER,m,u.__data)}}}B.bindBuffer(B.UNIFORM_BUFFER,null)}function n(k,l,S,U){let N=k.value,p=l+"_"+S;if(U[p]===void 0)return typeof N=="number"||typeof N=="boolean"?U[p]=N:U[p]=N.clone(),!0;{let d=U[p];if(typeof N=="number"||typeof N=="boolean"){if(d!==N)return U[p]=N,!0}else if(d.equals(N)===!1)return d.copy(N),!0}return!1}function c(k){let l=k.uniforms,S=0,U=16;for(let p=0,d=l.length;p<d;p++){let M=Array.isArray(l[p])?l[p]:[l[p]];for(let G=0,u=M.length;G<u;G++){let m=M[G],O=Array.isArray(m.value)?m.value:[m.value];for(let v=0,X=O.length;v<X;v++){let j=O[v],iA=w(j),P=S%U,eA=P%iA.boundary,wA=P+eA;S+=eA,wA!==0&&U-wA<iA.storage&&(S+=U-wA),m.__data=new Float32Array(iA.storage/Float32Array.BYTES_PER_ELEMENT),m.__offset=S,S+=iA.storage}}}let N=S%U;return N>0&&(S+=U-N),k.__size=S,k.__cache={},this}function w(k){let l={boundary:0,storage:0};return typeof k=="number"||typeof k=="boolean"?(l.boundary=4,l.storage=4):k.isVector2?(l.boundary=8,l.storage=8):k.isVector3||k.isColor?(l.boundary=16,l.storage=12):k.isVector4?(l.boundary=16,l.storage=16):k.isMatrix3?(l.boundary=48,l.storage=48):k.isMatrix4?(l.boundary=64,l.storage=64):k.isTexture?console.warn("THREE.WebGLRenderer: Texture samplers can not be part of an uniforms group."):console.warn("THREE.WebGLRenderer: Unsupported uniform value type.",k),l}function h(k){let l=k.target;l.removeEventListener("dispose",h);let S=i.indexOf(l.__bindingPointIndex);i.splice(S,1),B.deleteBuffer(C[l.id]),delete C[l.id],delete Q[l.id]}function r(){for(let k in C)B.deleteBuffer(C[k]);i=[],C={},Q={}}return{bind:o,update:t,dispose:r}}var ee=class{constructor(A={}){let{canvas:I=pr(),context:g=null,depth:C=!0,stencil:Q=!1,alpha:i=!1,antialias:E=!1,premultipliedAlpha:o=!0,preserveDrawingBuffer:t=!1,powerPreference:e="default",failIfMajorPerformanceCaveat:s=!1,reversedDepthBuffer:a=!1}=A;this.isWebGLRenderer=!0;let n;if(g!==null){if(typeof WebGLRenderingContext<"u"&&g instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");n=g.getContextAttributes().alpha}else n=i;let c=new Uint32Array(4),w=new Int32Array(4),h=null,r=null,k=[],l=[];this.domElement=I,this.debug={checkShaderErrors:!0,onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=qC,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let S=this,U=!1;this._outputColorSpace=dI;let N=0,p=0,d=null,M=-1,G=null,u=new tI,m=new tI,O=null,v=new fA(0),X=0,j=I.width,iA=I.height,P=1,eA=null,wA=null,FA=new tI(0,0,j,iA),XA=new tI(0,0,j,iA),hA=!1,JA=new wQ,MA=!1,b=!1,W=new YA,IA=new f,sA=new tI,oA={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},LA=!1;function nI(){return d===null?P:1}let R=g;function $A(K,H){return I.getContext(K,H)}try{let K={alpha:!0,depth:C,stencil:Q,antialias:E,premultipliedAlpha:o,preserveDrawingBuffer:t,powerPreference:e,failIfMajorPerformanceCaveat:s};if("setAttribute"in I&&I.setAttribute("data-engine",`three.js r${"180"}`),I.addEventListener("webglcontextlost",tA,!1),I.addEventListener("webglcontextrestored",lA,!1),I.addEventListener("webglcontextcreationerror",gA,!1),R===null){let H="webgl2";if(R=$A(H,K),R===null)throw $A(H)?new Error("Error creating WebGL context with your selected attributes."):new Error("Error creating WebGL context.")}}catch(K){throw console.error("THREE.WebGLRenderer: "+K.message),K}let TA,pA,DA,NI,kA,jA,jI,qI,F,y,x,z,AA,V,RA,EA,KA,UA,BA,cA,HA,NA,nA,PA;function q(){TA=new Wl(R),TA.init(),NA=new KG(R,TA),pA=new xl(R,TA,A,NA),DA=new kG(R,TA),pA.reversedDepthBuffer&&a&&DA.buffers.depth.setReversed(!0),NI=new Xl(R),kA=new eG,jA=new MG(R,TA,DA,kA,pA,NA,NI),jI=new Ol(S),qI=new Pl(S),F=new Cw(R),nA=new Hl(R,F),y=new jl(R,F,NI,nA),x=new $l(R,y,F,NI),BA=new zl(R,pA,jA),EA=new bl(kA),z=new tG(S,jI,qI,TA,pA,nA,EA),AA=new JG(S,kA),V=new aG,RA=new wG(TA),UA=new ml(S,jI,qI,DA,x,n,o),KA=new yG(S,x,pA),PA=new pG(R,NI,pA,DA),cA=new Tl(R,TA,NI),HA=new Vl(R,TA,NI),NI.programs=z.programs,S.capabilities=pA,S.extensions=TA,S.properties=kA,S.renderLists=V,S.shadowMap=KA,S.state=DA,S.info=NI}q();let QA=new Ga(S,R);this.xr=QA,this.getContext=function(){return R},this.getContextAttributes=function(){return R.getContextAttributes()},this.forceContextLoss=function(){let K=TA.get("WEBGL_lose_context");K&&K.loseContext()},this.forceContextRestore=function(){let K=TA.get("WEBGL_lose_context");K&&K.restoreContext()},this.getPixelRatio=function(){return P},this.setPixelRatio=function(K){K!==void 0&&(P=K,this.setSize(j,iA,!1))},this.getSize=function(K){return K.set(j,iA)},this.setSize=function(K,H,_=!0){if(QA.isPresenting){console.warn("THREE.WebGLRenderer: Can't change size while VR device is presenting.");return}j=K,iA=H,I.width=Math.floor(K*P),I.height=Math.floor(H*P),_===!0&&(I.style.width=K+"px",I.style.height=H+"px"),this.setViewport(0,0,K,H)},this.getDrawingBufferSize=function(K){return K.set(j*P,iA*P).floor()},this.setDrawingBufferSize=function(K,H,_){j=K,iA=H,P=_,I.width=Math.floor(K*_),I.height=Math.floor(H*_),this.setViewport(0,0,K,H)},this.getCurrentViewport=function(K){return K.copy(u)},this.getViewport=function(K){return K.copy(FA)},this.setViewport=function(K,H,_,Z){K.isVector4?FA.set(K.x,K.y,K.z,K.w):FA.set(K,H,_,Z),DA.viewport(u.copy(FA).multiplyScalar(P).round())},this.getScissor=function(K){return K.copy(XA)},this.setScissor=function(K,H,_,Z){K.isVector4?XA.set(K.x,K.y,K.z,K.w):XA.set(K,H,_,Z),DA.scissor(m.copy(XA).multiplyScalar(P).round())},this.getScissorTest=function(){return hA},this.setScissorTest=function(K){DA.setScissorTest(hA=K)},this.setOpaqueSort=function(K){eA=K},this.setTransparentSort=function(K){wA=K},this.getClearColor=function(K){return K.copy(UA.getClearColor())},this.setClearColor=function(){UA.setClearColor(...arguments)},this.getClearAlpha=function(){return UA.getClearAlpha()},this.setClearAlpha=function(){UA.setClearAlpha(...arguments)},this.clear=function(K=!0,H=!0,_=!0){let Z=0;if(K){let T=!1;if(d!==null){let CA=d.texture.format;T=CA===pt||CA===Jt||CA===Ft}if(T){let CA=d.texture.type,rA=CA===zg||CA===eC||CA===UQ||CA===FQ||CA===Kt||CA===Ut,yA=UA.getClearColor(),SA=UA.getClearAlpha(),mA=yA.r,xA=yA.g,uA=yA.b;rA?(c[0]=mA,c[1]=xA,c[2]=uA,c[3]=SA,R.clearBufferuiv(R.COLOR,0,c)):(w[0]=mA,w[1]=xA,w[2]=uA,w[3]=SA,R.clearBufferiv(R.COLOR,0,w))}else Z|=R.COLOR_BUFFER_BIT}H&&(Z|=R.DEPTH_BUFFER_BIT),_&&(Z|=R.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),R.clear(Z)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.dispose=function(){I.removeEventListener("webglcontextlost",tA,!1),I.removeEventListener("webglcontextrestored",lA,!1),I.removeEventListener("webglcontextcreationerror",gA,!1),UA.dispose(),V.dispose(),RA.dispose(),kA.dispose(),jI.dispose(),qI.dispose(),x.dispose(),nA.dispose(),PA.dispose(),z.dispose(),QA.dispose(),QA.removeEventListener("sessionstart",AC),QA.removeEventListener("sessionend",sn),gB.stop()};function tA(K){K.preventDefault(),console.log("THREE.WebGLRenderer: Context Lost."),U=!0}function lA(){console.log("THREE.WebGLRenderer: Context Restored."),U=!1;let K=NI.autoReset,H=KA.enabled,_=KA.autoUpdate,Z=KA.needsUpdate,T=KA.type;q(),NI.autoReset=K,KA.enabled=H,KA.autoUpdate=_,KA.needsUpdate=Z,KA.type=T}function gA(K){console.error("THREE.WebGLRenderer: A WebGL context could not be created. Reason: ",K.statusMessage)}function $(K){let H=K.target;H.removeEventListener("dispose",$),GA(H)}function GA(K){OA(K),kA.remove(K)}function OA(K){let H=kA.get(K).programs;H!==void 0&&(H.forEach(function(_){z.releaseProgram(_)}),K.isShaderMaterial&&z.releaseShaderCache(K))}this.renderBufferDirect=function(K,H,_,Z,T,CA){H===null&&(H=oA);let rA=T.isMesh&&T.matrixWorld.determinant()<0,yA=Th(K,H,_,Z,T);DA.setMaterial(Z,rA);let SA=_.index,mA=1;if(Z.wireframe===!0){if(SA=y.getWireframeAttribute(_),SA===void 0)return;mA=2}let xA=_.drawRange,uA=_.attributes.position,CI=xA.start*mA,hI=(xA.start+xA.count)*mA;CA!==null&&(CI=Math.max(CI,CA.start*mA),hI=Math.min(hI,(CA.start+CA.count)*mA)),SA!==null?(CI=Math.max(CI,0),hI=Math.min(hI,SA.count)):uA!=null&&(CI=Math.max(CI,0),hI=Math.min(hI,uA.count));let uI=hI-CI;if(uI<0||uI===1/0)return;nA.setup(T,Z,yA,_,SA);let KI,lI=cA;if(SA!==null&&(KI=F.get(SA),lI=HA,lI.setIndex(KI)),T.isMesh)Z.wireframe===!0?(DA.setLineWidth(Z.wireframeLinewidth*nI()),lI.setMode(R.LINES)):lI.setMode(R.TRIANGLES);else if(T.isLine){let qA=Z.linewidth;qA===void 0&&(qA=1),DA.setLineWidth(qA*nI()),T.isLineSegments?lI.setMode(R.LINES):T.isLineLoop?lI.setMode(R.LINE_LOOP):lI.setMode(R.LINE_STRIP)}else T.isPoints?lI.setMode(R.POINTS):T.isSprite&&lI.setMode(R.TRIANGLES);if(T.isBatchedMesh)if(T._multiDrawInstances!==null)sQ("THREE.WebGLRenderer: renderMultiDrawInstances has been deprecated and will be removed in r184. Append to renderMultiDraw arguments and use indirection."),lI.renderMultiDrawInstances(T._multiDrawStarts,T._multiDrawCounts,T._multiDrawCount,T._multiDrawInstances);else if(TA.get("WEBGL_multi_draw"))lI.renderMultiDraw(T._multiDrawStarts,T._multiDrawCounts,T._multiDrawCount);else{let qA=T._multiDrawStarts,JI=T._multiDrawCounts,oI=T._multiDrawCount,Sg=SA?F.get(SA).bytesPerElement:1,HB=kA.get(Z).currentProgram.getUniforms();for(let lg=0;lg<oI;lg++)HB.setValue(R,"_gl_DrawID",lg),lI.render(qA[lg]/Sg,JI[lg])}else if(T.isInstancedMesh)lI.renderInstances(CI,uI,T.count);else if(_.isInstancedBufferGeometry){let qA=_._maxInstanceCount!==void 0?_._maxInstanceCount:1/0,JI=Math.min(_.instanceCount,qA);lI.renderInstances(CI,uI,JI)}else lI.render(CI,uI)};function GI(K,H,_){K.transparent===!0&&K.side===Yg&&K.forceSinglePass===!1?(K.side=ag,K.needsUpdate=!0,KE(K,H,_),K.side=Vg,K.needsUpdate=!0,KE(K,H,_),K.side=Yg):KE(K,H,_)}this.compile=function(K,H,_=null){_===null&&(_=K),r=RA.get(_),r.init(H),l.push(r),_.traverseVisible(function(T){T.isLight&&T.layers.test(H.layers)&&(r.pushLight(T),T.castShadow&&r.pushShadow(T))}),K!==_&&K.traverseVisible(function(T){T.isLight&&T.layers.test(H.layers)&&(r.pushLight(T),T.castShadow&&r.pushShadow(T))}),r.setupLights();let Z=new Set;return K.traverse(function(T){if(!(T.isMesh||T.isPoints||T.isLine||T.isSprite))return;let CA=T.material;if(CA)if(Array.isArray(CA))for(let rA=0;rA<CA.length;rA++){let yA=CA[rA];GI(yA,_,T),Z.add(yA)}else GI(CA,_,T),Z.add(CA)}),r=l.pop(),Z},this.compileAsync=function(K,H,_=null){let Z=this.compile(K,H,_);return new Promise(T=>{function CA(){if(Z.forEach(function(rA){kA.get(rA).currentProgram.isReady()&&Z.delete(rA)}),Z.size===0){T(K);return}setTimeout(CA,10)}TA.get("KHR_parallel_shader_compile")!==null?CA():setTimeout(CA,10)})};let sI=null;function rC(K){sI&&sI(K)}function AC(){gB.stop()}function sn(){gB.start()}let gB=new Qh;gB.setAnimationLoop(rC),typeof self<"u"&&gB.setContext(self),this.setAnimationLoop=function(K){sI=K,QA.setAnimationLoop(K),K===null?gB.stop():gB.start()},QA.addEventListener("sessionstart",AC),QA.addEventListener("sessionend",sn),this.render=function(K,H){if(H!==void 0&&H.isCamera!==!0){console.error("THREE.WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(U===!0)return;if(K.matrixWorldAutoUpdate===!0&&K.updateMatrixWorld(),H.parent===null&&H.matrixWorldAutoUpdate===!0&&H.updateMatrixWorld(),QA.enabled===!0&&QA.isPresenting===!0&&(QA.cameraAutoUpdate===!0&&QA.updateCamera(H),H=QA.getCamera()),K.isScene===!0&&K.onBeforeRender(S,K,H,d),r=RA.get(K,l.length),r.init(H),l.push(r),W.multiplyMatrices(H.projectionMatrix,H.matrixWorldInverse),JA.setFromProjectionMatrix(W,Wg,H.reversedDepth),b=this.localClippingEnabled,MA=EA.init(this.clippingPlanes,b),h=V.get(K,k.length),h.init(),k.push(h),QA.enabled===!0&&QA.isPresenting===!0){let CA=S.xr.getDepthSensingMesh();CA!==null&&ke(CA,H,-1/0,S.sortObjects)}ke(K,H,0,S.sortObjects),h.finish(),S.sortObjects===!0&&h.sort(eA,wA),LA=QA.enabled===!1||QA.isPresenting===!1||QA.hasDepthSensing()===!1,LA&&UA.addToRenderList(h,K),this.info.render.frame++,MA===!0&&EA.beginShadows();let _=r.state.shadowsArray;KA.render(_,K,H),MA===!0&&EA.endShadows(),this.info.autoReset===!0&&this.info.reset();let Z=h.opaque,T=h.transmissive;if(r.setupLights(),H.isArrayCamera){let CA=H.cameras;if(T.length>0)for(let rA=0,yA=CA.length;rA<yA;rA++){let SA=CA[rA];nn(Z,T,K,SA)}LA&&UA.render(K);for(let rA=0,yA=CA.length;rA<yA;rA++){let SA=CA[rA];an(h,K,SA,SA.viewport)}}else T.length>0&&nn(Z,T,K,H),LA&&UA.render(K),an(h,K,H);d!==null&&p===0&&(jA.updateMultisampleRenderTarget(d),jA.updateRenderTargetMipmap(d)),K.isScene===!0&&K.onAfterRender(S,K,H),nA.resetDefaultState(),M=-1,G=null,l.pop(),l.length>0?(r=l[l.length-1],MA===!0&&EA.setGlobalState(S.clippingPlanes,r.state.camera)):r=null,k.pop(),k.length>0?h=k[k.length-1]:h=null};function ke(K,H,_,Z){if(K.visible===!1)return;if(K.layers.test(H.layers)){if(K.isGroup)_=K.renderOrder;else if(K.isLOD)K.autoUpdate===!0&&K.update(H);else if(K.isLight)r.pushLight(K),K.castShadow&&r.pushShadow(K);else if(K.isSprite){if(!K.frustumCulled||JA.intersectsSprite(K)){Z&&sA.setFromMatrixPosition(K.matrixWorld).applyMatrix4(W);let rA=x.update(K),yA=K.material;yA.visible&&h.push(K,rA,yA,_,sA.z,null)}}else if((K.isMesh||K.isLine||K.isPoints)&&(!K.frustumCulled||JA.intersectsObject(K))){let rA=x.update(K),yA=K.material;if(Z&&(K.boundingSphere!==void 0?(K.boundingSphere===null&&K.computeBoundingSphere(),sA.copy(K.boundingSphere.center)):(rA.boundingSphere===null&&rA.computeBoundingSphere(),sA.copy(rA.boundingSphere.center)),sA.applyMatrix4(K.matrixWorld).applyMatrix4(W)),Array.isArray(yA)){let SA=rA.groups;for(let mA=0,xA=SA.length;mA<xA;mA++){let uA=SA[mA],CI=yA[uA.materialIndex];CI&&CI.visible&&h.push(K,rA,CI,_,sA.z,uA)}}else yA.visible&&h.push(K,rA,yA,_,sA.z,null)}}let CA=K.children;for(let rA=0,yA=CA.length;rA<yA;rA++)ke(CA[rA],H,_,Z)}function an(K,H,_,Z){let T=K.opaque,CA=K.transmissive,rA=K.transparent;r.setupLightsView(_),MA===!0&&EA.setGlobalState(S.clippingPlanes,_),Z&&DA.viewport(u.copy(Z)),T.length>0&&ME(T,H,_),CA.length>0&&ME(CA,H,_),rA.length>0&&ME(rA,H,_),DA.buffers.depth.setTest(!0),DA.buffers.depth.setMask(!0),DA.buffers.color.setMask(!0),DA.setPolygonOffset(!1)}function nn(K,H,_,Z){if((_.isScene===!0?_.overrideMaterial:null)!==null)return;r.state.transmissionRenderTarget[Z.id]===void 0&&(r.state.transmissionRenderTarget[Z.id]=new fg(1,1,{generateMipmaps:!0,type:TA.has("EXT_color_buffer_half_float")||TA.has("EXT_color_buffer_float")?NQ:zg,minFilter:Xg,samples:4,stencilBuffer:Q,resolveDepthBuffer:!1,resolveStencilBuffer:!1,colorSpace:QI.workingColorSpace}));let CA=r.state.transmissionRenderTarget[Z.id],rA=Z.viewport||u;CA.setSize(rA.z*S.transmissionResolutionScale,rA.w*S.transmissionResolutionScale);let yA=S.getRenderTarget(),SA=S.getActiveCubeFace(),mA=S.getActiveMipmapLevel();S.setRenderTarget(CA),S.getClearColor(v),X=S.getClearAlpha(),X<1&&S.setClearColor(16777215,.5),S.clear(),LA&&UA.render(_);let xA=S.toneMapping;S.toneMapping=qC;let uA=Z.viewport;if(Z.viewport!==void 0&&(Z.viewport=void 0),r.setupLightsView(Z),MA===!0&&EA.setGlobalState(S.clippingPlanes,Z),ME(K,_,Z),jA.updateMultisampleRenderTarget(CA),jA.updateRenderTargetMipmap(CA),TA.has("WEBGL_multisampled_render_to_texture")===!1){let CI=!1;for(let hI=0,uI=H.length;hI<uI;hI++){let KI=H[hI],lI=KI.object,qA=KI.geometry,JI=KI.material,oI=KI.group;if(JI.side===Yg&&lI.layers.test(Z.layers)){let Sg=JI.side;JI.side=ag,JI.needsUpdate=!0,Dn(lI,_,Z,qA,JI,oI),JI.side=Sg,JI.needsUpdate=!0,CI=!0}}CI===!0&&(jA.updateMultisampleRenderTarget(CA),jA.updateRenderTargetMipmap(CA))}S.setRenderTarget(yA,SA,mA),S.setClearColor(v,X),uA!==void 0&&(Z.viewport=uA),S.toneMapping=xA}function ME(K,H,_){let Z=H.isScene===!0?H.overrideMaterial:null;for(let T=0,CA=K.length;T<CA;T++){let rA=K[T],yA=rA.object,SA=rA.geometry,mA=rA.group,xA=rA.material;xA.allowOverride===!0&&Z!==null&&(xA=Z),yA.layers.test(_.layers)&&Dn(yA,H,_,SA,xA,mA)}}function Dn(K,H,_,Z,T,CA){K.onBeforeRender(S,H,_,Z,T,CA),K.modelViewMatrix.multiplyMatrices(_.matrixWorldInverse,K.matrixWorld),K.normalMatrix.getNormalMatrix(K.modelViewMatrix),T.onBeforeRender(S,H,_,Z,K,CA),T.transparent===!0&&T.side===Yg&&T.forceSinglePass===!1?(T.side=ag,T.needsUpdate=!0,S.renderBufferDirect(_,H,Z,T,K,CA),T.side=Vg,T.needsUpdate=!0,S.renderBufferDirect(_,H,Z,T,K,CA),T.side=Yg):S.renderBufferDirect(_,H,Z,T,K,CA),K.onAfterRender(S,H,_,Z,T,CA)}function KE(K,H,_){H.isScene!==!0&&(H=oA);let Z=kA.get(K),T=r.state.lights,CA=r.state.shadowsArray,rA=T.state.version,yA=z.getParameters(K,T.state,CA,H,_),SA=z.getProgramCacheKey(yA),mA=Z.programs;Z.environment=K.isMeshStandardMaterial?H.environment:null,Z.fog=H.fog,Z.envMap=(K.isMeshStandardMaterial?qI:jI).get(K.envMap||Z.environment),Z.envMapRotation=Z.environment!==null&&K.envMap===null?H.environmentRotation:K.envMapRotation,mA===void 0&&(K.addEventListener("dispose",$),mA=new Map,Z.programs=mA);let xA=mA.get(SA);if(xA!==void 0){if(Z.currentProgram===xA&&Z.lightsStateVersion===rA)return hn(K,yA),xA}else yA.uniforms=z.getUniforms(K),K.onBeforeCompile(yA,S),xA=z.acquireProgram(yA,SA),mA.set(SA,xA),Z.uniforms=yA.uniforms;let uA=Z.uniforms;return(!K.isShaderMaterial&&!K.isRawShaderMaterial||K.clipping===!0)&&(uA.clippingPlanes=EA.uniform),hn(K,yA),Z.needsLights=bh(K),Z.lightsStateVersion=rA,Z.needsLights&&(uA.ambientLightColor.value=T.state.ambient,uA.lightProbe.value=T.state.probe,uA.directionalLights.value=T.state.directional,uA.directionalLightShadows.value=T.state.directionalShadow,uA.spotLights.value=T.state.spot,uA.spotLightShadows.value=T.state.spotShadow,uA.rectAreaLights.value=T.state.rectArea,uA.ltc_1.value=T.state.rectAreaLTC1,uA.ltc_2.value=T.state.rectAreaLTC2,uA.pointLights.value=T.state.point,uA.pointLightShadows.value=T.state.pointShadow,uA.hemisphereLights.value=T.state.hemi,uA.directionalShadowMap.value=T.state.directionalShadowMap,uA.directionalShadowMatrix.value=T.state.directionalShadowMatrix,uA.spotShadowMap.value=T.state.spotShadowMap,uA.spotLightMatrix.value=T.state.spotLightMatrix,uA.spotLightMap.value=T.state.spotLightMap,uA.pointShadowMap.value=T.state.pointShadowMap,uA.pointShadowMatrix.value=T.state.pointShadowMatrix),Z.currentProgram=xA,Z.uniformsList=null,xA}function rn(K){if(K.uniformsList===null){let H=K.currentProgram.getUniforms();K.uniformsList=uQ.seqWithValue(H.seq,K.uniforms)}return K.uniformsList}function hn(K,H){let _=kA.get(K);_.outputColorSpace=H.outputColorSpace,_.batching=H.batching,_.batchingColor=H.batchingColor,_.instancing=H.instancing,_.instancingColor=H.instancingColor,_.instancingMorph=H.instancingMorph,_.skinning=H.skinning,_.morphTargets=H.morphTargets,_.morphNormals=H.morphNormals,_.morphColors=H.morphColors,_.morphTargetsCount=H.morphTargetsCount,_.numClippingPlanes=H.numClippingPlanes,_.numIntersection=H.numClipIntersection,_.vertexAlphas=H.vertexAlphas,_.vertexTangents=H.vertexTangents,_.toneMapping=H.toneMapping}function Th(K,H,_,Z,T){H.isScene!==!0&&(H=oA),jA.resetTextureUnits();let CA=H.fog,rA=Z.isMeshStandardMaterial?H.environment:null,yA=d===null?S.outputColorSpace:d.isXRRenderTarget===!0?d.texture.colorSpace:Cg,SA=(Z.isMeshStandardMaterial?qI:jI).get(Z.envMap||rA),mA=Z.vertexColors===!0&&!!_.attributes.color&&_.attributes.color.itemSize===4,xA=!!_.attributes.tangent&&(!!Z.normalMap||Z.anisotropy>0),uA=!!_.morphAttributes.position,CI=!!_.morphAttributes.normal,hI=!!_.morphAttributes.color,uI=qC;Z.toneMapped&&(d===null||d.isXRRenderTarget===!0)&&(uI=S.toneMapping);let KI=_.morphAttributes.position||_.morphAttributes.normal||_.morphAttributes.color,lI=KI!==void 0?KI.length:0,qA=kA.get(Z),JI=r.state.lights;if(MA===!0&&(b===!0||K!==G)){let Eg=K===G&&Z.id===M;EA.setState(Z,K,Eg)}let oI=!1;Z.version===qA.__version?(qA.needsLights&&qA.lightsStateVersion!==JI.state.version||qA.outputColorSpace!==yA||T.isBatchedMesh&&qA.batching===!1||!T.isBatchedMesh&&qA.batching===!0||T.isBatchedMesh&&qA.batchingColor===!0&&T.colorTexture===null||T.isBatchedMesh&&qA.batchingColor===!1&&T.colorTexture!==null||T.isInstancedMesh&&qA.instancing===!1||!T.isInstancedMesh&&qA.instancing===!0||T.isSkinnedMesh&&qA.skinning===!1||!T.isSkinnedMesh&&qA.skinning===!0||T.isInstancedMesh&&qA.instancingColor===!0&&T.instanceColor===null||T.isInstancedMesh&&qA.instancingColor===!1&&T.instanceColor!==null||T.isInstancedMesh&&qA.instancingMorph===!0&&T.morphTexture===null||T.isInstancedMesh&&qA.instancingMorph===!1&&T.morphTexture!==null||qA.envMap!==SA||Z.fog===!0&&qA.fog!==CA||qA.numClippingPlanes!==void 0&&(qA.numClippingPlanes!==EA.numPlanes||qA.numIntersection!==EA.numIntersection)||qA.vertexAlphas!==mA||qA.vertexTangents!==xA||qA.morphTargets!==uA||qA.morphNormals!==CI||qA.morphColors!==hI||qA.toneMapping!==uI||qA.morphTargetsCount!==lI)&&(oI=!0):(oI=!0,qA.__version=Z.version);let Sg=qA.currentProgram;oI===!0&&(Sg=KE(Z,H,T));let HB=!1,lg=!1,mQ=!1,pI=Sg.getUniforms(),Rg=qA.uniforms;if(DA.useProgram(Sg.program)&&(HB=!0,lg=!0,mQ=!0),Z.id!==M&&(M=Z.id,lg=!0),HB||G!==K){DA.buffers.depth.getReversed()&&K.reversedDepth!==!0&&(K._reversedDepth=!0,K.updateProjectionMatrix()),pI.setValue(R,"projectionMatrix",K.projectionMatrix),pI.setValue(R,"viewMatrix",K.matrixWorldInverse);let ng=pI.map.cameraPosition;ng!==void 0&&ng.setValue(R,IA.setFromMatrixPosition(K.matrixWorld)),pA.logarithmicDepthBuffer&&pI.setValue(R,"logDepthBufFC",2/(Math.log(K.far+1)/Math.LN2)),(Z.isMeshPhongMaterial||Z.isMeshToonMaterial||Z.isMeshLambertMaterial||Z.isMeshBasicMaterial||Z.isMeshStandardMaterial||Z.isShaderMaterial)&&pI.setValue(R,"isOrthographic",K.isOrthographicCamera===!0),G!==K&&(G=K,lg=!0,mQ=!0)}if(T.isSkinnedMesh){pI.setOptional(R,T,"bindMatrix"),pI.setOptional(R,T,"bindMatrixInverse");let Eg=T.skeleton;Eg&&(Eg.boneTexture===null&&Eg.computeBoneTexture(),pI.setValue(R,"boneTexture",Eg.boneTexture,jA))}T.isBatchedMesh&&(pI.setOptional(R,T,"batchingTexture"),pI.setValue(R,"batchingTexture",T._matricesTexture,jA),pI.setOptional(R,T,"batchingIdTexture"),pI.setValue(R,"batchingIdTexture",T._indirectTexture,jA),pI.setOptional(R,T,"batchingColorTexture"),T._colorsTexture!==null&&pI.setValue(R,"batchingColorTexture",T._colorsTexture,jA));let dg=_.morphAttributes;if((dg.position!==void 0||dg.normal!==void 0||dg.color!==void 0)&&BA.update(T,_,Sg),(lg||qA.receiveShadow!==T.receiveShadow)&&(qA.receiveShadow=T.receiveShadow,pI.setValue(R,"receiveShadow",T.receiveShadow)),Z.isMeshGouraudMaterial&&Z.envMap!==null&&(Rg.envMap.value=SA,Rg.flipEnvMap.value=SA.isCubeTexture&&SA.isRenderTargetTexture===!1?-1:1),Z.isMeshStandardMaterial&&Z.envMap===null&&H.environment!==null&&(Rg.envMapIntensity.value=H.environmentIntensity),lg&&(pI.setValue(R,"toneMappingExposure",S.toneMappingExposure),qA.needsLights&&xh(Rg,mQ),CA&&Z.fog===!0&&AA.refreshFogUniforms(Rg,CA),AA.refreshMaterialUniforms(Rg,Z,P,iA,r.state.transmissionRenderTarget[K.id]),uQ.upload(R,rn(qA),Rg,jA)),Z.isShaderMaterial&&Z.uniformsNeedUpdate===!0&&(uQ.upload(R,rn(qA),Rg,jA),Z.uniformsNeedUpdate=!1),Z.isSpriteMaterial&&pI.setValue(R,"center",T.center),pI.setValue(R,"modelViewMatrix",T.modelViewMatrix),pI.setValue(R,"normalMatrix",T.normalMatrix),pI.setValue(R,"modelMatrix",T.matrixWorld),Z.isShaderMaterial||Z.isRawShaderMaterial){let Eg=Z.uniformsGroups;for(let ng=0,Me=Eg.length;ng<Me;ng++){let CB=Eg[ng];PA.update(CB,Sg),PA.bind(CB,Sg)}}return Sg}function xh(K,H){K.ambientLightColor.needsUpdate=H,K.lightProbe.needsUpdate=H,K.directionalLights.needsUpdate=H,K.directionalLightShadows.needsUpdate=H,K.pointLights.needsUpdate=H,K.pointLightShadows.needsUpdate=H,K.spotLights.needsUpdate=H,K.spotLightShadows.needsUpdate=H,K.rectAreaLights.needsUpdate=H,K.hemisphereLights.needsUpdate=H}function bh(K){return K.isMeshLambertMaterial||K.isMeshToonMaterial||K.isMeshPhongMaterial||K.isMeshStandardMaterial||K.isShadowMaterial||K.isShaderMaterial&&K.lights===!0}this.getActiveCubeFace=function(){return N},this.getActiveMipmapLevel=function(){return p},this.getRenderTarget=function(){return d},this.setRenderTargetTextures=function(K,H,_){let Z=kA.get(K);Z.__autoAllocateDepthBuffer=K.resolveDepthBuffer===!1,Z.__autoAllocateDepthBuffer===!1&&(Z.__useRenderToTexture=!1),kA.get(K.texture).__webglTexture=H,kA.get(K.depthTexture).__webglTexture=Z.__autoAllocateDepthBuffer?void 0:_,Z.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(K,H){let _=kA.get(K);_.__webglFramebuffer=H,_.__useDefaultFramebuffer=H===void 0};let Oh=R.createFramebuffer();this.setRenderTarget=function(K,H=0,_=0){d=K,N=H,p=_;let Z=!0,T=null,CA=!1,rA=!1;if(K){let SA=kA.get(K);if(SA.__useDefaultFramebuffer!==void 0)DA.bindFramebuffer(R.FRAMEBUFFER,null),Z=!1;else if(SA.__webglFramebuffer===void 0)jA.setupRenderTarget(K);else if(SA.__hasExternalTextures)jA.rebindTextures(K,kA.get(K.texture).__webglTexture,kA.get(K.depthTexture).__webglTexture);else if(K.depthBuffer){let uA=K.depthTexture;if(SA.__boundDepthTexture!==uA){if(uA!==null&&kA.has(uA)&&(K.width!==uA.image.width||K.height!==uA.image.height))throw new Error("WebGLRenderTarget: Attached DepthTexture is initialized to the incorrect size.");jA.setupDepthRenderbuffer(K)}}let mA=K.texture;(mA.isData3DTexture||mA.isDataArrayTexture||mA.isCompressedArrayTexture)&&(rA=!0);let xA=kA.get(K).__webglFramebuffer;K.isWebGLCubeRenderTarget?(Array.isArray(xA[H])?T=xA[H][_]:T=xA[H],CA=!0):K.samples>0&&jA.useMultisampledRTT(K)===!1?T=kA.get(K).__webglMultisampledFramebuffer:Array.isArray(xA)?T=xA[_]:T=xA,u.copy(K.viewport),m.copy(K.scissor),O=K.scissorTest}else u.copy(FA).multiplyScalar(P).floor(),m.copy(XA).multiplyScalar(P).floor(),O=hA;if(_!==0&&(T=Oh),DA.bindFramebuffer(R.FRAMEBUFFER,T)&&Z&&DA.drawBuffers(K,T),DA.viewport(u),DA.scissor(m),DA.setScissorTest(O),CA){let SA=kA.get(K.texture);R.framebufferTexture2D(R.FRAMEBUFFER,R.COLOR_ATTACHMENT0,R.TEXTURE_CUBE_MAP_POSITIVE_X+H,SA.__webglTexture,_)}else if(rA){let SA=H;for(let mA=0;mA<K.textures.length;mA++){let xA=kA.get(K.textures[mA]);R.framebufferTextureLayer(R.FRAMEBUFFER,R.COLOR_ATTACHMENT0+mA,xA.__webglTexture,_,SA)}}else if(K!==null&&_!==0){let SA=kA.get(K.texture);R.framebufferTexture2D(R.FRAMEBUFFER,R.COLOR_ATTACHMENT0,R.TEXTURE_2D,SA.__webglTexture,_)}M=-1},this.readRenderTargetPixels=function(K,H,_,Z,T,CA,rA,yA=0){if(!(K&&K.isWebGLRenderTarget)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let SA=kA.get(K).__webglFramebuffer;if(K.isWebGLCubeRenderTarget&&rA!==void 0&&(SA=SA[rA]),SA){DA.bindFramebuffer(R.FRAMEBUFFER,SA);try{let mA=K.textures[yA],xA=mA.format,uA=mA.type;if(!pA.textureFormatReadable(xA)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(!pA.textureTypeReadable(uA)){console.error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}H>=0&&H<=K.width-Z&&_>=0&&_<=K.height-T&&(K.textures.length>1&&R.readBuffer(R.COLOR_ATTACHMENT0+yA),R.readPixels(H,_,Z,T,NA.convert(xA),NA.convert(uA),CA))}finally{let mA=d!==null?kA.get(d).__webglFramebuffer:null;DA.bindFramebuffer(R.FRAMEBUFFER,mA)}}},this.readRenderTargetPixelsAsync=async function(K,H,_,Z,T,CA,rA,yA=0){if(!(K&&K.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let SA=kA.get(K).__webglFramebuffer;if(K.isWebGLCubeRenderTarget&&rA!==void 0&&(SA=SA[rA]),SA)if(H>=0&&H<=K.width-Z&&_>=0&&_<=K.height-T){DA.bindFramebuffer(R.FRAMEBUFFER,SA);let mA=K.textures[yA],xA=mA.format,uA=mA.type;if(!pA.textureFormatReadable(xA))throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(!pA.textureTypeReadable(uA))throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let CI=R.createBuffer();R.bindBuffer(R.PIXEL_PACK_BUFFER,CI),R.bufferData(R.PIXEL_PACK_BUFFER,CA.byteLength,R.STREAM_READ),K.textures.length>1&&R.readBuffer(R.COLOR_ATTACHMENT0+yA),R.readPixels(H,_,Z,T,NA.convert(xA),NA.convert(uA),0);let hI=d!==null?kA.get(d).__webglFramebuffer:null;DA.bindFramebuffer(R.FRAMEBUFFER,hI);let uI=R.fenceSync(R.SYNC_GPU_COMMANDS_COMPLETE,0);return R.flush(),await Rr(R,uI,4),R.bindBuffer(R.PIXEL_PACK_BUFFER,CI),R.getBufferSubData(R.PIXEL_PACK_BUFFER,0,CA),R.deleteBuffer(CI),R.deleteSync(uI),CA}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(K,H=null,_=0){let Z=Math.pow(2,-_),T=Math.floor(K.image.width*Z),CA=Math.floor(K.image.height*Z),rA=H!==null?H.x:0,yA=H!==null?H.y:0;jA.setTexture2D(K,0),R.copyTexSubImage2D(R.TEXTURE_2D,_,0,0,rA,yA,T,CA),DA.unbindTexture()};let _h=R.createFramebuffer(),Zh=R.createFramebuffer();this.copyTextureToTexture=function(K,H,_=null,Z=null,T=0,CA=null){CA===null&&(T!==0?(sQ("WebGLRenderer: copyTextureToTexture function signature has changed to support src and dst mipmap levels."),CA=T,T=0):CA=0);let rA,yA,SA,mA,xA,uA,CI,hI,uI,KI=K.isCompressedTexture?K.mipmaps[CA]:K.image;if(_!==null)rA=_.max.x-_.min.x,yA=_.max.y-_.min.y,SA=_.isBox3?_.max.z-_.min.z:1,mA=_.min.x,xA=_.min.y,uA=_.isBox3?_.min.z:0;else{let dg=Math.pow(2,-T);rA=Math.floor(KI.width*dg),yA=Math.floor(KI.height*dg),K.isDataArrayTexture?SA=KI.depth:K.isData3DTexture?SA=Math.floor(KI.depth*dg):SA=1,mA=0,xA=0,uA=0}Z!==null?(CI=Z.x,hI=Z.y,uI=Z.z):(CI=0,hI=0,uI=0);let lI=NA.convert(H.format),qA=NA.convert(H.type),JI;H.isData3DTexture?(jA.setTexture3D(H,0),JI=R.TEXTURE_3D):H.isDataArrayTexture||H.isCompressedArrayTexture?(jA.setTexture2DArray(H,0),JI=R.TEXTURE_2D_ARRAY):(jA.setTexture2D(H,0),JI=R.TEXTURE_2D),R.pixelStorei(R.UNPACK_FLIP_Y_WEBGL,H.flipY),R.pixelStorei(R.UNPACK_PREMULTIPLY_ALPHA_WEBGL,H.premultiplyAlpha),R.pixelStorei(R.UNPACK_ALIGNMENT,H.unpackAlignment);let oI=R.getParameter(R.UNPACK_ROW_LENGTH),Sg=R.getParameter(R.UNPACK_IMAGE_HEIGHT),HB=R.getParameter(R.UNPACK_SKIP_PIXELS),lg=R.getParameter(R.UNPACK_SKIP_ROWS),mQ=R.getParameter(R.UNPACK_SKIP_IMAGES);R.pixelStorei(R.UNPACK_ROW_LENGTH,KI.width),R.pixelStorei(R.UNPACK_IMAGE_HEIGHT,KI.height),R.pixelStorei(R.UNPACK_SKIP_PIXELS,mA),R.pixelStorei(R.UNPACK_SKIP_ROWS,xA),R.pixelStorei(R.UNPACK_SKIP_IMAGES,uA);let pI=K.isDataArrayTexture||K.isData3DTexture,Rg=H.isDataArrayTexture||H.isData3DTexture;if(K.isDepthTexture){let dg=kA.get(K),Eg=kA.get(H),ng=kA.get(dg.__renderTarget),Me=kA.get(Eg.__renderTarget);DA.bindFramebuffer(R.READ_FRAMEBUFFER,ng.__webglFramebuffer),DA.bindFramebuffer(R.DRAW_FRAMEBUFFER,Me.__webglFramebuffer);for(let CB=0;CB<SA;CB++)pI&&(R.framebufferTextureLayer(R.READ_FRAMEBUFFER,R.COLOR_ATTACHMENT0,kA.get(K).__webglTexture,T,uA+CB),R.framebufferTextureLayer(R.DRAW_FRAMEBUFFER,R.COLOR_ATTACHMENT0,kA.get(H).__webglTexture,CA,uI+CB)),R.blitFramebuffer(mA,xA,rA,yA,CI,hI,rA,yA,R.DEPTH_BUFFER_BIT,R.NEAREST);DA.bindFramebuffer(R.READ_FRAMEBUFFER,null),DA.bindFramebuffer(R.DRAW_FRAMEBUFFER,null)}else if(T!==0||K.isRenderTargetTexture||kA.has(K)){let dg=kA.get(K),Eg=kA.get(H);DA.bindFramebuffer(R.READ_FRAMEBUFFER,_h),DA.bindFramebuffer(R.DRAW_FRAMEBUFFER,Zh);for(let ng=0;ng<SA;ng++)pI?R.framebufferTextureLayer(R.READ_FRAMEBUFFER,R.COLOR_ATTACHMENT0,dg.__webglTexture,T,uA+ng):R.framebufferTexture2D(R.READ_FRAMEBUFFER,R.COLOR_ATTACHMENT0,R.TEXTURE_2D,dg.__webglTexture,T),Rg?R.framebufferTextureLayer(R.DRAW_FRAMEBUFFER,R.COLOR_ATTACHMENT0,Eg.__webglTexture,CA,uI+ng):R.framebufferTexture2D(R.DRAW_FRAMEBUFFER,R.COLOR_ATTACHMENT0,R.TEXTURE_2D,Eg.__webglTexture,CA),T!==0?R.blitFramebuffer(mA,xA,rA,yA,CI,hI,rA,yA,R.COLOR_BUFFER_BIT,R.NEAREST):Rg?R.copyTexSubImage3D(JI,CA,CI,hI,uI+ng,mA,xA,rA,yA):R.copyTexSubImage2D(JI,CA,CI,hI,mA,xA,rA,yA);DA.bindFramebuffer(R.READ_FRAMEBUFFER,null),DA.bindFramebuffer(R.DRAW_FRAMEBUFFER,null)}else Rg?K.isDataTexture||K.isData3DTexture?R.texSubImage3D(JI,CA,CI,hI,uI,rA,yA,SA,lI,qA,KI.data):H.isCompressedArrayTexture?R.compressedTexSubImage3D(JI,CA,CI,hI,uI,rA,yA,SA,lI,KI.data):R.texSubImage3D(JI,CA,CI,hI,uI,rA,yA,SA,lI,qA,KI):K.isDataTexture?R.texSubImage2D(R.TEXTURE_2D,CA,CI,hI,rA,yA,lI,qA,KI.data):K.isCompressedTexture?R.compressedTexSubImage2D(R.TEXTURE_2D,CA,CI,hI,KI.width,KI.height,lI,KI.data):R.texSubImage2D(R.TEXTURE_2D,CA,CI,hI,rA,yA,lI,qA,KI);R.pixelStorei(R.UNPACK_ROW_LENGTH,oI),R.pixelStorei(R.UNPACK_IMAGE_HEIGHT,Sg),R.pixelStorei(R.UNPACK_SKIP_PIXELS,HB),R.pixelStorei(R.UNPACK_SKIP_ROWS,lg),R.pixelStorei(R.UNPACK_SKIP_IMAGES,mQ),CA===0&&H.generateMipmaps&&R.generateMipmap(JI),DA.unbindTexture()},this.initRenderTarget=function(K){kA.get(K).__webglFramebuffer===void 0&&jA.setupRenderTarget(K)},this.initTexture=function(K){K.isCubeTexture?jA.setTextureCube(K,0):K.isData3DTexture?jA.setTexture3D(K,0):K.isDataArrayTexture||K.isCompressedArrayTexture?jA.setTexture2DArray(K,0):jA.setTexture2D(K,0),DA.unbindTexture()},this.resetState=function(){N=0,p=0,d=null,DA.reset(),nA.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Wg}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(A){this._outputColorSpace=A;let I=this.getContext();I.drawingBufferColorSpace=QI._getDrawingBufferColorSpace(A),I.unpackColorSpace=QI._getUnpackColorSpace()}};function Ma(B,A){if(A===$s)return console.warn("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Geometry already defined as triangles."),B;if(A===pQ||A===hE){let I=B.getIndex();if(I===null){let i=[],E=B.getAttribute("position");if(E!==void 0){for(let o=0;o<E.count;o++)i.push(o);B.setIndex(i),I=B.getIndex()}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Undefined position attribute. Processing not possible."),B}let g=I.count-2,C=[];if(A===pQ)for(let i=1;i<=g;i++)C.push(I.getX(0)),C.push(I.getX(i)),C.push(I.getX(i+1));else for(let i=0;i<g;i++)i%2===0?(C.push(I.getX(i)),C.push(I.getX(i+1)),C.push(I.getX(i+2))):(C.push(I.getX(i+2)),C.push(I.getX(i+1)),C.push(I.getX(i)));C.length/3!==g&&console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unable to generate correct amount of triangles.");let Q=B.clone();return Q.setIndex(C),Q.clearGroups(),Q}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unknown draw mode:",A),B}var ae=class extends oC{constructor(A){super(A),this.dracoLoader=null,this.ktx2Loader=null,this.meshoptDecoder=null,this.pluginCallbacks=[],this.register(function(I){return new Ra(I)}),this.register(function(I){return new da(I)}),this.register(function(I){return new xa(I)}),this.register(function(I){return new ba(I)}),this.register(function(I){return new Oa(I)}),this.register(function(I){return new fa(I)}),this.register(function(I){return new Ya(I)}),this.register(function(I){return new qa(I)}),this.register(function(I){return new La(I)}),this.register(function(I){return new pa(I)}),this.register(function(I){return new ma(I)}),this.register(function(I){return new ua(I)}),this.register(function(I){return new Ta(I)}),this.register(function(I){return new Ha(I)}),this.register(function(I){return new Fa(I)}),this.register(function(I){return new _a(I)}),this.register(function(I){return new Za(I)})}load(A,I,g,C){let Q=this,i;if(this.resourcePath!=="")i=this.resourcePath;else if(this.path!==""){let t=fC.extractUrlBase(A);i=fC.resolveURL(t,this.path)}else i=fC.extractUrlBase(A);this.manager.itemStart(A);let E=function(t){C?C(t):console.error(t),Q.manager.itemError(A),Q.manager.itemEnd(A)},o=new kQ(this.manager);o.setPath(this.path),o.setResponseType("arraybuffer"),o.setRequestHeader(this.requestHeader),o.setWithCredentials(this.withCredentials),o.load(A,function(t){try{Q.parse(t,i,function(e){I(e),Q.manager.itemEnd(A)},E)}catch(e){E(e)}},g,E)}setDRACOLoader(A){return this.dracoLoader=A,this}setKTX2Loader(A){return this.ktx2Loader=A,this}setMeshoptDecoder(A){return this.meshoptDecoder=A,this}register(A){return this.pluginCallbacks.indexOf(A)===-1&&this.pluginCallbacks.push(A),this}unregister(A){return this.pluginCallbacks.indexOf(A)!==-1&&this.pluginCallbacks.splice(this.pluginCallbacks.indexOf(A),1),this}parse(A,I,g,C){let Q,i={},E={},o=new TextDecoder;if(typeof A=="string")Q=JSON.parse(A);else if(A instanceof ArrayBuffer)if(o.decode(new Uint8Array(A,0,4))===rh){try{i[gI.KHR_BINARY_GLTF]=new va(A)}catch(s){C&&C(s);return}Q=JSON.parse(i[gI.KHR_BINARY_GLTF].content)}else Q=JSON.parse(o.decode(A));else Q=A;if(Q.asset===void 0||Q.asset.version[0]<2){C&&C(new Error("THREE.GLTFLoader: Unsupported asset. glTF versions >=2.0 are supported."));return}let t=new $a(Q,{path:I||this.resourcePath||"",crossOrigin:this.crossOrigin,requestHeader:this.requestHeader,manager:this.manager,ktx2Loader:this.ktx2Loader,meshoptDecoder:this.meshoptDecoder});t.fileLoader.setRequestHeader(this.requestHeader);for(let e=0;e<this.pluginCallbacks.length;e++){let s=this.pluginCallbacks[e](t);s.name||console.error("THREE.GLTFLoader: Invalid plugin found: missing name"),E[s.name]=s,i[s.name]=!0}if(Q.extensionsUsed)for(let e=0;e<Q.extensionsUsed.length;++e){let s=Q.extensionsUsed[e],a=Q.extensionsRequired||[];switch(s){case gI.KHR_MATERIALS_UNLIT:i[s]=new Ja;break;case gI.KHR_DRACO_MESH_COMPRESSION:i[s]=new Pa(Q,this.dracoLoader);break;case gI.KHR_TEXTURE_TRANSFORM:i[s]=new Wa;break;case gI.KHR_MESH_QUANTIZATION:i[s]=new ja;break;default:a.indexOf(s)>=0&&E[s]===void 0&&console.warn('THREE.GLTFLoader: Unknown extension "'+s+'".')}}t.setExtensions(i),t.setPlugins(E),t.parse(g,C)}parseAsync(A,I){let g=this;return new Promise(function(C,Q){g.parse(A,I,C,Q)})}};function RG(){let B={};return{get:function(A){return B[A]},add:function(A,I){B[A]=I},remove:function(A){delete B[A]},removeAll:function(){B={}}}}var gI={KHR_BINARY_GLTF:"KHR_binary_glTF",KHR_DRACO_MESH_COMPRESSION:"KHR_draco_mesh_compression",KHR_LIGHTS_PUNCTUAL:"KHR_lights_punctual",KHR_MATERIALS_CLEARCOAT:"KHR_materials_clearcoat",KHR_MATERIALS_DISPERSION:"KHR_materials_dispersion",KHR_MATERIALS_IOR:"KHR_materials_ior",KHR_MATERIALS_SHEEN:"KHR_materials_sheen",KHR_MATERIALS_SPECULAR:"KHR_materials_specular",KHR_MATERIALS_TRANSMISSION:"KHR_materials_transmission",KHR_MATERIALS_IRIDESCENCE:"KHR_materials_iridescence",KHR_MATERIALS_ANISOTROPY:"KHR_materials_anisotropy",KHR_MATERIALS_UNLIT:"KHR_materials_unlit",KHR_MATERIALS_VOLUME:"KHR_materials_volume",KHR_TEXTURE_BASISU:"KHR_texture_basisu",KHR_TEXTURE_TRANSFORM:"KHR_texture_transform",KHR_MESH_QUANTIZATION:"KHR_mesh_quantization",KHR_MATERIALS_EMISSIVE_STRENGTH:"KHR_materials_emissive_strength",EXT_MATERIALS_BUMP:"EXT_materials_bump",EXT_TEXTURE_WEBP:"EXT_texture_webp",EXT_TEXTURE_AVIF:"EXT_texture_avif",EXT_MESHOPT_COMPRESSION:"EXT_meshopt_compression",EXT_MESH_GPU_INSTANCING:"EXT_mesh_gpu_instancing"},Fa=class{constructor(A){this.parser=A,this.name=gI.KHR_LIGHTS_PUNCTUAL,this.cache={refs:{},uses:{}}}_markDefs(){let A=this.parser,I=this.parser.json.nodes||[];for(let g=0,C=I.length;g<C;g++){let Q=I[g];Q.extensions&&Q.extensions[this.name]&&Q.extensions[this.name].light!==void 0&&A._addNodeRef(this.cache,Q.extensions[this.name].light)}}_loadLight(A){let I=this.parser,g="light:"+A,C=I.cache.get(g);if(C)return C;let Q=I.json,o=((Q.extensions&&Q.extensions[this.name]||{}).lights||[])[A],t,e=new fA(16777215);o.color!==void 0&&e.setRGB(o.color[0],o.color[1],o.color[2],Cg);let s=o.range!==void 0?o.range:0;switch(o.type){case"directional":t=new zC(e),t.target.position.set(0,0,-1),t.add(t.target);break;case"point":t=new EE(e),t.distance=s;break;case"spot":t=new iE(e),t.distance=s,o.spot=o.spot||{},o.spot.innerConeAngle=o.spot.innerConeAngle!==void 0?o.spot.innerConeAngle:0,o.spot.outerConeAngle=o.spot.outerConeAngle!==void 0?o.spot.outerConeAngle:Math.PI/4,t.angle=o.spot.outerConeAngle,t.penumbra=1-o.spot.innerConeAngle/o.spot.outerConeAngle,t.target.position.set(0,0,-1),t.add(t.target);break;default:throw new Error("THREE.GLTFLoader: Unexpected light type: "+o.type)}return t.position.set(0,0,0),aC(t,o),o.intensity!==void 0&&(t.intensity=o.intensity),t.name=I.createUniqueName(o.name||"light_"+A),C=Promise.resolve(t),I.cache.add(g,C),C}getDependency(A,I){if(A==="light")return this._loadLight(I)}createNodeAttachment(A){let I=this,g=this.parser,Q=g.json.nodes[A],E=(Q.extensions&&Q.extensions[this.name]||{}).light;return E===void 0?null:this._loadLight(E).then(function(o){return g._getNodeRef(I.cache,E,o)})}},Ja=class{constructor(){this.name=gI.KHR_MATERIALS_UNLIT}getMaterialType(){return Kg}extendParams(A,I,g){let C=[];A.color=new fA(1,1,1),A.opacity=1;let Q=I.pbrMetallicRoughness;if(Q){if(Array.isArray(Q.baseColorFactor)){let i=Q.baseColorFactor;A.color.setRGB(i[0],i[1],i[2],Cg),A.opacity=i[3]}Q.baseColorTexture!==void 0&&C.push(g.assignTexture(A,"map",Q.baseColorTexture,dI))}return Promise.all(C)}},pa=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_EMISSIVE_STRENGTH}extendMaterialParams(A,I){let C=this.parser.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=C.extensions[this.name].emissiveStrength;return Q!==void 0&&(I.emissiveIntensity=Q),Promise.resolve()}},Ra=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_CLEARCOAT}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let g=this.parser,C=g.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=[],i=C.extensions[this.name];if(i.clearcoatFactor!==void 0&&(I.clearcoat=i.clearcoatFactor),i.clearcoatTexture!==void 0&&Q.push(g.assignTexture(I,"clearcoatMap",i.clearcoatTexture)),i.clearcoatRoughnessFactor!==void 0&&(I.clearcoatRoughness=i.clearcoatRoughnessFactor),i.clearcoatRoughnessTexture!==void 0&&Q.push(g.assignTexture(I,"clearcoatRoughnessMap",i.clearcoatRoughnessTexture)),i.clearcoatNormalTexture!==void 0&&(Q.push(g.assignTexture(I,"clearcoatNormalMap",i.clearcoatNormalTexture)),i.clearcoatNormalTexture.scale!==void 0)){let E=i.clearcoatNormalTexture.scale;I.clearcoatNormalScale=new WA(E,E)}return Promise.all(Q)}},da=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_DISPERSION}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let C=this.parser.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=C.extensions[this.name];return I.dispersion=Q.dispersion!==void 0?Q.dispersion:0,Promise.resolve()}},ua=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_IRIDESCENCE}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let g=this.parser,C=g.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=[],i=C.extensions[this.name];return i.iridescenceFactor!==void 0&&(I.iridescence=i.iridescenceFactor),i.iridescenceTexture!==void 0&&Q.push(g.assignTexture(I,"iridescenceMap",i.iridescenceTexture)),i.iridescenceIor!==void 0&&(I.iridescenceIOR=i.iridescenceIor),I.iridescenceThicknessRange===void 0&&(I.iridescenceThicknessRange=[100,400]),i.iridescenceThicknessMinimum!==void 0&&(I.iridescenceThicknessRange[0]=i.iridescenceThicknessMinimum),i.iridescenceThicknessMaximum!==void 0&&(I.iridescenceThicknessRange[1]=i.iridescenceThicknessMaximum),i.iridescenceThicknessTexture!==void 0&&Q.push(g.assignTexture(I,"iridescenceThicknessMap",i.iridescenceThicknessTexture)),Promise.all(Q)}},fa=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_SHEEN}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let g=this.parser,C=g.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=[];I.sheenColor=new fA(0,0,0),I.sheenRoughness=0,I.sheen=1;let i=C.extensions[this.name];if(i.sheenColorFactor!==void 0){let E=i.sheenColorFactor;I.sheenColor.setRGB(E[0],E[1],E[2],Cg)}return i.sheenRoughnessFactor!==void 0&&(I.sheenRoughness=i.sheenRoughnessFactor),i.sheenColorTexture!==void 0&&Q.push(g.assignTexture(I,"sheenColorMap",i.sheenColorTexture,dI)),i.sheenRoughnessTexture!==void 0&&Q.push(g.assignTexture(I,"sheenRoughnessMap",i.sheenRoughnessTexture)),Promise.all(Q)}},Ya=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_TRANSMISSION}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let g=this.parser,C=g.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=[],i=C.extensions[this.name];return i.transmissionFactor!==void 0&&(I.transmission=i.transmissionFactor),i.transmissionTexture!==void 0&&Q.push(g.assignTexture(I,"transmissionMap",i.transmissionTexture)),Promise.all(Q)}},qa=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_VOLUME}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let g=this.parser,C=g.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=[],i=C.extensions[this.name];I.thickness=i.thicknessFactor!==void 0?i.thicknessFactor:0,i.thicknessTexture!==void 0&&Q.push(g.assignTexture(I,"thicknessMap",i.thicknessTexture)),I.attenuationDistance=i.attenuationDistance||1/0;let E=i.attenuationColor||[1,1,1];return I.attenuationColor=new fA().setRGB(E[0],E[1],E[2],Cg),Promise.all(Q)}},La=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_IOR}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let C=this.parser.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=C.extensions[this.name];return I.ior=Q.ior!==void 0?Q.ior:1.5,Promise.resolve()}},ma=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_SPECULAR}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let g=this.parser,C=g.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=[],i=C.extensions[this.name];I.specularIntensity=i.specularFactor!==void 0?i.specularFactor:1,i.specularTexture!==void 0&&Q.push(g.assignTexture(I,"specularIntensityMap",i.specularTexture));let E=i.specularColorFactor||[1,1,1];return I.specularColor=new fA().setRGB(E[0],E[1],E[2],Cg),i.specularColorTexture!==void 0&&Q.push(g.assignTexture(I,"specularColorMap",i.specularColorTexture,dI)),Promise.all(Q)}},Ha=class{constructor(A){this.parser=A,this.name=gI.EXT_MATERIALS_BUMP}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let g=this.parser,C=g.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=[],i=C.extensions[this.name];return I.bumpScale=i.bumpFactor!==void 0?i.bumpFactor:1,i.bumpTexture!==void 0&&Q.push(g.assignTexture(I,"bumpMap",i.bumpTexture)),Promise.all(Q)}},Ta=class{constructor(A){this.parser=A,this.name=gI.KHR_MATERIALS_ANISOTROPY}getMaterialType(A){let g=this.parser.json.materials[A];return!g.extensions||!g.extensions[this.name]?null:cg}extendMaterialParams(A,I){let g=this.parser,C=g.json.materials[A];if(!C.extensions||!C.extensions[this.name])return Promise.resolve();let Q=[],i=C.extensions[this.name];return i.anisotropyStrength!==void 0&&(I.anisotropy=i.anisotropyStrength),i.anisotropyRotation!==void 0&&(I.anisotropyRotation=i.anisotropyRotation),i.anisotropyTexture!==void 0&&Q.push(g.assignTexture(I,"anisotropyMap",i.anisotropyTexture)),Promise.all(Q)}},xa=class{constructor(A){this.parser=A,this.name=gI.KHR_TEXTURE_BASISU}loadTexture(A){let I=this.parser,g=I.json,C=g.textures[A];if(!C.extensions||!C.extensions[this.name])return null;let Q=C.extensions[this.name],i=I.options.ktx2Loader;if(!i){if(g.extensionsRequired&&g.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setKTX2Loader must be called before loading KTX2 textures");return null}return I.loadTextureImage(A,Q.source,i)}},ba=class{constructor(A){this.parser=A,this.name=gI.EXT_TEXTURE_WEBP}loadTexture(A){let I=this.name,g=this.parser,C=g.json,Q=C.textures[A];if(!Q.extensions||!Q.extensions[I])return null;let i=Q.extensions[I],E=C.images[i.source],o=g.textureLoader;if(E.uri){let t=g.options.manager.getHandler(E.uri);t!==null&&(o=t)}return g.loadTextureImage(A,i.source,o)}},Oa=class{constructor(A){this.parser=A,this.name=gI.EXT_TEXTURE_AVIF}loadTexture(A){let I=this.name,g=this.parser,C=g.json,Q=C.textures[A];if(!Q.extensions||!Q.extensions[I])return null;let i=Q.extensions[I],E=C.images[i.source],o=g.textureLoader;if(E.uri){let t=g.options.manager.getHandler(E.uri);t!==null&&(o=t)}return g.loadTextureImage(A,i.source,o)}},_a=class{constructor(A){this.name=gI.EXT_MESHOPT_COMPRESSION,this.parser=A}loadBufferView(A){let I=this.parser.json,g=I.bufferViews[A];if(g.extensions&&g.extensions[this.name]){let C=g.extensions[this.name],Q=this.parser.getDependency("buffer",C.buffer),i=this.parser.options.meshoptDecoder;if(!i||!i.supported){if(I.extensionsRequired&&I.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setMeshoptDecoder must be called before loading compressed files");return null}return Q.then(function(E){let o=C.byteOffset||0,t=C.byteLength||0,e=C.count,s=C.byteStride,a=new Uint8Array(E,o,t);return i.decodeGltfBufferAsync?i.decodeGltfBufferAsync(e,s,a,C.mode,C.filter).then(function(n){return n.buffer}):i.ready.then(function(){let n=new ArrayBuffer(e*s);return i.decodeGltfBuffer(new Uint8Array(n),e,s,a,C.mode,C.filter),n})})}else return null}},Za=class{constructor(A){this.name=gI.EXT_MESH_GPU_INSTANCING,this.parser=A}createNodeMesh(A){let I=this.parser.json,g=I.nodes[A];if(!g.extensions||!g.extensions[this.name]||g.mesh===void 0)return null;let C=I.meshes[g.mesh];for(let t of C.primitives)if(t.mode!==Lg.TRIANGLES&&t.mode!==Lg.TRIANGLE_STRIP&&t.mode!==Lg.TRIANGLE_FAN&&t.mode!==void 0)return null;let i=g.extensions[this.name].attributes,E=[],o={};for(let t in i)E.push(this.parser.getDependency("accessor",i[t]).then(e=>(o[t]=e,o[t])));return E.length<1?null:(E.push(this.parser.createNodeMesh(A)),Promise.all(E).then(t=>{let e=t.pop(),s=e.isGroup?e.children:[e],a=t[0].count,n=[];for(let c of s){let w=new YA,h=new f,r=new MI,k=new f(1,1,1),l=new kB(c.geometry,c.material,a);for(let S=0;S<a;S++)o.TRANSLATION&&h.fromBufferAttribute(o.TRANSLATION,S),o.ROTATION&&r.fromBufferAttribute(o.ROTATION,S),o.SCALE&&k.fromBufferAttribute(o.SCALE,S),l.setMatrixAt(S,w.compose(h,r,k));for(let S in o)if(S==="_COLOR_0"){let U=o[S];l.instanceColor=new VC(U.array,U.itemSize,U.normalized)}else S!=="TRANSLATION"&&S!=="ROTATION"&&S!=="SCALE"&&c.geometry.setAttribute(S,o[S]);FI.prototype.copy.call(l,c),this.parser.assignFinalMaterial(l),n.push(l)}return e.isGroup?(e.clear(),e.add(...n),e):n[0]}))}},rh="glTF",wE=12,sh={JSON:1313821514,BIN:5130562},va=class{constructor(A){this.name=gI.KHR_BINARY_GLTF,this.content=null,this.body=null;let I=new DataView(A,0,wE),g=new TextDecoder;if(this.header={magic:g.decode(new Uint8Array(A.slice(0,4))),version:I.getUint32(4,!0),length:I.getUint32(8,!0)},this.header.magic!==rh)throw new Error("THREE.GLTFLoader: Unsupported glTF-Binary header.");if(this.header.version<2)throw new Error("THREE.GLTFLoader: Legacy binary file detected.");let C=this.header.length-wE,Q=new DataView(A,wE),i=0;for(;i<C;){let E=Q.getUint32(i,!0);i+=4;let o=Q.getUint32(i,!0);if(i+=4,o===sh.JSON){let t=new Uint8Array(A,wE+i,E);this.content=g.decode(t)}else if(o===sh.BIN){let t=wE+i;this.body=A.slice(t,t+E)}i+=E}if(this.content===null)throw new Error("THREE.GLTFLoader: JSON content not found.")}},Pa=class{constructor(A,I){if(!I)throw new Error("THREE.GLTFLoader: No DRACOLoader instance provided.");this.name=gI.KHR_DRACO_MESH_COMPRESSION,this.json=A,this.dracoLoader=I,this.dracoLoader.preload()}decodePrimitive(A,I){let g=this.json,C=this.dracoLoader,Q=A.extensions[this.name].bufferView,i=A.extensions[this.name].attributes,E={},o={},t={};for(let e in i){let s=Xa[e]||e.toLowerCase();E[s]=i[e]}for(let e in A.attributes){let s=Xa[e]||e.toLowerCase();if(i[e]!==void 0){let a=g.accessors[A.attributes[e]],n=YQ[a.componentType];t[s]=n.name,o[s]=a.normalized===!0}}return I.getDependency("bufferView",Q).then(function(e){return new Promise(function(s,a){C.decodeDracoFile(e,function(n){for(let c in n.attributes){let w=n.attributes[c],h=o[c];h!==void 0&&(w.normalized=h)}s(n)},E,t,Cg,a)})})}},Wa=class{constructor(){this.name=gI.KHR_TEXTURE_TRANSFORM}extendTexture(A,I){return(I.texCoord===void 0||I.texCoord===A.channel)&&I.offset===void 0&&I.rotation===void 0&&I.scale===void 0||(A=A.clone(),I.texCoord!==void 0&&(A.channel=I.texCoord),I.offset!==void 0&&A.offset.fromArray(I.offset),I.rotation!==void 0&&(A.rotation=I.rotation),I.scale!==void 0&&A.repeat.fromArray(I.scale),A.needsUpdate=!0),A}},ja=class{constructor(){this.name=gI.KHR_MESH_QUANTIZATION}},ne=class extends JC{constructor(A,I,g,C){super(A,I,g,C)}copySampleValue_(A){let I=this.resultBuffer,g=this.sampleValues,C=this.valueSize,Q=A*C*3+C;for(let i=0;i!==C;i++)I[i]=g[Q+i];return I}interpolate_(A,I,g,C){let Q=this.resultBuffer,i=this.sampleValues,E=this.valueSize,o=E*2,t=E*3,e=C-I,s=(g-I)/e,a=s*s,n=a*s,c=A*t,w=c-t,h=-2*n+3*a,r=n-a,k=1-h,l=r-a+s;for(let S=0;S!==E;S++){let U=i[w+S+E],N=i[w+S+o]*e,p=i[c+S+E],d=i[c+S]*e;Q[S]=k*U+l*N+h*p+r*d}return Q}},dG=new MI,Va=class extends ne{interpolate_(A,I,g,C){let Q=super.interpolate_(A,I,g,C);return dG.fromArray(Q).normalize().toArray(Q),Q}},Lg={FLOAT:5126,FLOAT_MAT3:35675,FLOAT_MAT4:35676,FLOAT_VEC2:35664,FLOAT_VEC3:35665,FLOAT_VEC4:35666,LINEAR:9729,REPEAT:10497,SAMPLER_2D:35678,POINTS:0,LINES:1,LINE_LOOP:2,LINE_STRIP:3,TRIANGLES:4,TRIANGLE_STRIP:5,TRIANGLE_FAN:6,UNSIGNED_BYTE:5121,UNSIGNED_SHORT:5123},YQ={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},ah={9728:gg,9729:eg,9984:kt,9985:KQ,9986:pB,9987:Xg},nh={33071:gC,33648:oQ,10497:WC},Ka={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT2:4,MAT3:9,MAT4:16},Xa={POSITION:"position",NORMAL:"normal",TANGENT:"tangent",TEXCOORD_0:"uv",TEXCOORD_1:"uv1",TEXCOORD_2:"uv2",TEXCOORD_3:"uv3",COLOR_0:"color",WEIGHTS_0:"skinWeight",JOINTS_0:"skinIndex"},AB={scale:"scale",translation:"position",rotation:"quaternion",weights:"morphTargetInfluences"},uG={CUBICSPLINE:void 0,LINEAR:SB,STEP:wB},Ua={OPAQUE:"OPAQUE",MASK:"MASK",BLEND:"BLEND"};function fG(B){return B.DefaultMaterial===void 0&&(B.DefaultMaterial=new FC({color:16777215,emissive:0,metalness:1,roughness:1,transparent:!1,depthTest:!0,side:Vg})),B.DefaultMaterial}function qB(B,A,I){for(let g in I.extensions)B[g]===void 0&&(A.userData.gltfExtensions=A.userData.gltfExtensions||{},A.userData.gltfExtensions[g]=I.extensions[g])}function aC(B,A){A.extras!==void 0&&(typeof A.extras=="object"?Object.assign(B.userData,A.extras):console.warn("THREE.GLTFLoader: Ignoring primitive type .extras, "+A.extras))}function YG(B,A,I){let g=!1,C=!1,Q=!1;for(let t=0,e=A.length;t<e;t++){let s=A[t];if(s.POSITION!==void 0&&(g=!0),s.NORMAL!==void 0&&(C=!0),s.COLOR_0!==void 0&&(Q=!0),g&&C&&Q)break}if(!g&&!C&&!Q)return Promise.resolve(B);let i=[],E=[],o=[];for(let t=0,e=A.length;t<e;t++){let s=A[t];if(g){let a=s.POSITION!==void 0?I.getDependency("accessor",s.POSITION):B.attributes.position;i.push(a)}if(C){let a=s.NORMAL!==void 0?I.getDependency("accessor",s.NORMAL):B.attributes.normal;E.push(a)}if(Q){let a=s.COLOR_0!==void 0?I.getDependency("accessor",s.COLOR_0):B.attributes.color;o.push(a)}}return Promise.all([Promise.all(i),Promise.all(E),Promise.all(o)]).then(function(t){let e=t[0],s=t[1],a=t[2];return g&&(B.morphAttributes.position=e),C&&(B.morphAttributes.normal=s),Q&&(B.morphAttributes.color=a),B.morphTargetsRelative=!0,B})}function qG(B,A){if(B.updateMorphTargets(),A.weights!==void 0)for(let I=0,g=A.weights.length;I<g;I++)B.morphTargetInfluences[I]=A.weights[I];if(A.extras&&Array.isArray(A.extras.targetNames)){let I=A.extras.targetNames;if(B.morphTargetInfluences.length===I.length){B.morphTargetDictionary={};for(let g=0,C=I.length;g<C;g++)B.morphTargetDictionary[I[g]]=g}else console.warn("THREE.GLTFLoader: Invalid extras.targetNames length. Ignoring names.")}}function LG(B){let A,I=B.extensions&&B.extensions[gI.KHR_DRACO_MESH_COMPRESSION];if(I?A="draco:"+I.bufferView+":"+I.indices+":"+Na(I.attributes):A=B.indices+":"+Na(B.attributes)+":"+B.mode,B.targets!==void 0)for(let g=0,C=B.targets.length;g<C;g++)A+=":"+Na(B.targets[g]);return A}function Na(B){let A="",I=Object.keys(B).sort();for(let g=0,C=I.length;g<C;g++)A+=I[g]+":"+B[I[g]]+";";return A}function za(B){switch(B){case Int8Array:return 1/127;case Uint8Array:return 1/255;case Int16Array:return 1/32767;case Uint16Array:return 1/65535;default:throw new Error("THREE.GLTFLoader: Unsupported normalized accessor component type.")}}function mG(B){return B.search(/\.jpe?g($|\?)/i)>0||B.search(/^data\:image\/jpeg/)===0?"image/jpeg":B.search(/\.webp($|\?)/i)>0||B.search(/^data\:image\/webp/)===0?"image/webp":B.search(/\.ktx2($|\?)/i)>0||B.search(/^data\:image\/ktx2/)===0?"image/ktx2":"image/png"}var HG=new YA,$a=class{constructor(A={},I={}){this.json=A,this.extensions={},this.plugins={},this.options=I,this.cache=new RG,this.associations=new Map,this.primitiveCache={},this.nodeCache={},this.meshCache={refs:{},uses:{}},this.cameraCache={refs:{},uses:{}},this.lightCache={refs:{},uses:{}},this.sourceCache={},this.textureCache={},this.nodeNamesUsed={};let g=!1,C=-1,Q=!1,i=-1;if(typeof navigator<"u"){let E=navigator.userAgent;g=/^((?!chrome|android).)*safari/i.test(E)===!0;let o=E.match(/Version\/(\d+)/);C=g&&o?parseInt(o[1],10):-1,Q=E.indexOf("Firefox")>-1,i=Q?E.match(/Firefox\/([0-9]+)\./)[1]:-1}typeof createImageBitmap>"u"||g&&C<17||Q&&i<98?this.textureLoader=new CE(this.options.manager):this.textureLoader=new oE(this.options.manager),this.textureLoader.setCrossOrigin(this.options.crossOrigin),this.textureLoader.setRequestHeader(this.options.requestHeader),this.fileLoader=new kQ(this.options.manager),this.fileLoader.setResponseType("arraybuffer"),this.options.crossOrigin==="use-credentials"&&this.fileLoader.setWithCredentials(!0)}setExtensions(A){this.extensions=A}setPlugins(A){this.plugins=A}parse(A,I){let g=this,C=this.json,Q=this.extensions;this.cache.removeAll(),this.nodeCache={},this._invokeAll(function(i){return i._markDefs&&i._markDefs()}),Promise.all(this._invokeAll(function(i){return i.beforeRoot&&i.beforeRoot()})).then(function(){return Promise.all([g.getDependencies("scene"),g.getDependencies("animation"),g.getDependencies("camera")])}).then(function(i){let E={scene:i[0][C.scene||0],scenes:i[0],animations:i[1],cameras:i[2],asset:C.asset,parser:g,userData:{}};return qB(Q,E,C),aC(E,C),Promise.all(g._invokeAll(function(o){return o.afterRoot&&o.afterRoot(E)})).then(function(){for(let o of E.scenes)o.updateMatrixWorld();A(E)})}).catch(I)}_markDefs(){let A=this.json.nodes||[],I=this.json.skins||[],g=this.json.meshes||[];for(let C=0,Q=I.length;C<Q;C++){let i=I[C].joints;for(let E=0,o=i.length;E<o;E++)A[i[E]].isBone=!0}for(let C=0,Q=A.length;C<Q;C++){let i=A[C];i.mesh!==void 0&&(this._addNodeRef(this.meshCache,i.mesh),i.skin!==void 0&&(g[i.mesh].isSkinnedMesh=!0)),i.camera!==void 0&&this._addNodeRef(this.cameraCache,i.camera)}}_addNodeRef(A,I){I!==void 0&&(A.refs[I]===void 0&&(A.refs[I]=A.uses[I]=0),A.refs[I]++)}_getNodeRef(A,I,g){if(A.refs[I]<=1)return g;let C=g.clone(),Q=(i,E)=>{let o=this.associations.get(i);o!=null&&this.associations.set(E,o);for(let[t,e]of i.children.entries())Q(e,E.children[t])};return Q(g,C),C.name+="_instance_"+A.uses[I]++,C}_invokeOne(A){let I=Object.values(this.plugins);I.push(this);for(let g=0;g<I.length;g++){let C=A(I[g]);if(C)return C}return null}_invokeAll(A){let I=Object.values(this.plugins);I.unshift(this);let g=[];for(let C=0;C<I.length;C++){let Q=A(I[C]);Q&&g.push(Q)}return g}getDependency(A,I){let g=A+":"+I,C=this.cache.get(g);if(!C){switch(A){case"scene":C=this.loadScene(I);break;case"node":C=this._invokeOne(function(Q){return Q.loadNode&&Q.loadNode(I)});break;case"mesh":C=this._invokeOne(function(Q){return Q.loadMesh&&Q.loadMesh(I)});break;case"accessor":C=this.loadAccessor(I);break;case"bufferView":C=this._invokeOne(function(Q){return Q.loadBufferView&&Q.loadBufferView(I)});break;case"buffer":C=this.loadBuffer(I);break;case"material":C=this._invokeOne(function(Q){return Q.loadMaterial&&Q.loadMaterial(I)});break;case"texture":C=this._invokeOne(function(Q){return Q.loadTexture&&Q.loadTexture(I)});break;case"skin":C=this.loadSkin(I);break;case"animation":C=this._invokeOne(function(Q){return Q.loadAnimation&&Q.loadAnimation(I)});break;case"camera":C=this.loadCamera(I);break;default:if(C=this._invokeOne(function(Q){return Q!=this&&Q.getDependency&&Q.getDependency(A,I)}),!C)throw new Error("Unknown type: "+A);break}this.cache.add(g,C)}return C}getDependencies(A){let I=this.cache.get(A);if(!I){let g=this,C=this.json[A+(A==="mesh"?"es":"s")]||[];I=Promise.all(C.map(function(Q,i){return g.getDependency(A,i)})),this.cache.add(A,I)}return I}loadBuffer(A){let I=this.json.buffers[A],g=this.fileLoader;if(I.type&&I.type!=="arraybuffer")throw new Error("THREE.GLTFLoader: "+I.type+" buffer type is not supported.");if(I.uri===void 0&&A===0)return Promise.resolve(this.extensions[gI.KHR_BINARY_GLTF].body);let C=this.options;return new Promise(function(Q,i){g.load(fC.resolveURL(I.uri,C.path),Q,void 0,function(){i(new Error('THREE.GLTFLoader: Failed to load buffer "'+I.uri+'".'))})})}loadBufferView(A){let I=this.json.bufferViews[A];return this.getDependency("buffer",I.buffer).then(function(g){let C=I.byteLength||0,Q=I.byteOffset||0;return g.slice(Q,Q+C)})}loadAccessor(A){let I=this,g=this.json,C=this.json.accessors[A];if(C.bufferView===void 0&&C.sparse===void 0){let i=Ka[C.type],E=YQ[C.componentType],o=C.normalized===!0,t=new E(C.count*i);return Promise.resolve(new bI(t,i,o))}let Q=[];return C.bufferView!==void 0?Q.push(this.getDependency("bufferView",C.bufferView)):Q.push(null),C.sparse!==void 0&&(Q.push(this.getDependency("bufferView",C.sparse.indices.bufferView)),Q.push(this.getDependency("bufferView",C.sparse.values.bufferView))),Promise.all(Q).then(function(i){let E=i[0],o=Ka[C.type],t=YQ[C.componentType],e=t.BYTES_PER_ELEMENT,s=e*o,a=C.byteOffset||0,n=C.bufferView!==void 0?g.bufferViews[C.bufferView].byteStride:void 0,c=C.normalized===!0,w,h;if(n&&n!==s){let r=Math.floor(a/n),k="InterleavedBuffer:"+C.bufferView+":"+C.componentType+":"+r+":"+C.count,l=I.cache.get(k);l||(w=new t(E,r*n,C.count*n/e),l=new rQ(w,n/e),I.cache.add(k,l)),h=new hQ(l,o,a%n/e,c)}else E===null?w=new t(C.count*o):w=new t(E,a,C.count*o),h=new bI(w,o,c);if(C.sparse!==void 0){let r=Ka.SCALAR,k=YQ[C.sparse.indices.componentType],l=C.sparse.indices.byteOffset||0,S=C.sparse.values.byteOffset||0,U=new k(i[1],l,C.sparse.count*r),N=new t(i[2],S,C.sparse.count*o);E!==null&&(h=new bI(h.array.slice(),h.itemSize,h.normalized)),h.normalized=!1;for(let p=0,d=U.length;p<d;p++){let M=U[p];if(h.setX(M,N[p*o]),o>=2&&h.setY(M,N[p*o+1]),o>=3&&h.setZ(M,N[p*o+2]),o>=4&&h.setW(M,N[p*o+3]),o>=5)throw new Error("THREE.GLTFLoader: Unsupported itemSize in sparse BufferAttribute.")}h.normalized=c}return h})}loadTexture(A){let I=this.json,g=this.options,Q=I.textures[A].source,i=I.images[Q],E=this.textureLoader;if(i.uri){let o=g.manager.getHandler(i.uri);o!==null&&(E=o)}return this.loadTextureImage(A,Q,E)}loadTextureImage(A,I,g){let C=this,Q=this.json,i=Q.textures[A],E=Q.images[I],o=(E.uri||E.bufferView)+":"+i.sampler;if(this.textureCache[o])return this.textureCache[o];let t=this.loadImageSource(I,g).then(function(e){e.flipY=!1,e.name=i.name||E.name||"",e.name===""&&typeof E.uri=="string"&&E.uri.startsWith("data:image/")===!1&&(e.name=E.uri);let a=(Q.samplers||{})[i.sampler]||{};return e.magFilter=ah[a.magFilter]||eg,e.minFilter=ah[a.minFilter]||Xg,e.wrapS=nh[a.wrapS]||WC,e.wrapT=nh[a.wrapT]||WC,e.generateMipmaps=!e.isCompressedTexture&&e.minFilter!==gg&&e.minFilter!==eg,C.associations.set(e,{textures:A}),e}).catch(function(){return null});return this.textureCache[o]=t,t}loadImageSource(A,I){let g=this,C=this.json,Q=this.options;if(this.sourceCache[A]!==void 0)return this.sourceCache[A].then(s=>s.clone());let i=C.images[A],E=self.URL||self.webkitURL,o=i.uri||"",t=!1;if(i.bufferView!==void 0)o=g.getDependency("bufferView",i.bufferView).then(function(s){t=!0;let a=new Blob([s],{type:i.mimeType});return o=E.createObjectURL(a),o});else if(i.uri===void 0)throw new Error("THREE.GLTFLoader: Image "+A+" is missing URI and bufferView");let e=Promise.resolve(o).then(function(s){return new Promise(function(a,n){let c=a;I.isImageBitmapLoader===!0&&(c=function(w){let h=new ZI(w);h.needsUpdate=!0,a(h)}),I.load(fC.resolveURL(s,Q.path),c,void 0,n)})}).then(function(s){return t===!0&&E.revokeObjectURL(o),aC(s,i),s.userData.mimeType=i.mimeType||mG(i.uri),s}).catch(function(s){throw console.error("THREE.GLTFLoader: Couldn't load texture",o),s});return this.sourceCache[A]=e,e}assignTexture(A,I,g,C){let Q=this;return this.getDependency("texture",g.index).then(function(i){if(!i)return null;if(g.texCoord!==void 0&&g.texCoord>0&&(i=i.clone(),i.channel=g.texCoord),Q.extensions[gI.KHR_TEXTURE_TRANSFORM]){let E=g.extensions!==void 0?g.extensions[gI.KHR_TEXTURE_TRANSFORM]:void 0;if(E){let o=Q.associations.get(i);i=Q.extensions[gI.KHR_TEXTURE_TRANSFORM].extendTexture(i,E),Q.associations.set(i,o)}}return C!==void 0&&(i.colorSpace=C),A[I]=i,i})}assignFinalMaterial(A){let I=A.geometry,g=A.material,C=I.attributes.tangent===void 0,Q=I.attributes.color!==void 0,i=I.attributes.normal===void 0;if(A.isPoints){let E="PointsMaterial:"+g.uuid,o=this.cache.get(E);o||(o=new lQ,hg.prototype.copy.call(o,g),o.color.copy(g.color),o.map=g.map,o.sizeAttenuation=!1,this.cache.add(E,o)),g=o}else if(A.isLine){let E="LineBasicMaterial:"+g.uuid,o=this.cache.get(E);o||(o=new SQ,hg.prototype.copy.call(o,g),o.color.copy(g.color),o.map=g.map,this.cache.add(E,o)),g=o}if(C||Q||i){let E="ClonedMaterial:"+g.uuid+":";C&&(E+="derivative-tangents:"),Q&&(E+="vertex-colors:"),i&&(E+="flat-shading:");let o=this.cache.get(E);o||(o=g.clone(),Q&&(o.vertexColors=!0),i&&(o.flatShading=!0),C&&(o.normalScale&&(o.normalScale.y*=-1),o.clearcoatNormalScale&&(o.clearcoatNormalScale.y*=-1)),this.cache.add(E,o),this.associations.set(o,this.associations.get(g))),g=o}A.material=g}getMaterialType(){return FC}loadMaterial(A){let I=this,g=this.json,C=this.extensions,Q=g.materials[A],i,E={},o=Q.extensions||{},t=[];if(o[gI.KHR_MATERIALS_UNLIT]){let s=C[gI.KHR_MATERIALS_UNLIT];i=s.getMaterialType(),t.push(s.extendParams(E,Q,I))}else{let s=Q.pbrMetallicRoughness||{};if(E.color=new fA(1,1,1),E.opacity=1,Array.isArray(s.baseColorFactor)){let a=s.baseColorFactor;E.color.setRGB(a[0],a[1],a[2],Cg),E.opacity=a[3]}s.baseColorTexture!==void 0&&t.push(I.assignTexture(E,"map",s.baseColorTexture,dI)),E.metalness=s.metallicFactor!==void 0?s.metallicFactor:1,E.roughness=s.roughnessFactor!==void 0?s.roughnessFactor:1,s.metallicRoughnessTexture!==void 0&&(t.push(I.assignTexture(E,"metalnessMap",s.metallicRoughnessTexture)),t.push(I.assignTexture(E,"roughnessMap",s.metallicRoughnessTexture))),i=this._invokeOne(function(a){return a.getMaterialType&&a.getMaterialType(A)}),t.push(Promise.all(this._invokeAll(function(a){return a.extendMaterialParams&&a.extendMaterialParams(A,E)})))}Q.doubleSided===!0&&(E.side=Yg);let e=Q.alphaMode||Ua.OPAQUE;if(e===Ua.BLEND?(E.transparent=!0,E.depthWrite=!1):(E.transparent=!1,e===Ua.MASK&&(E.alphaTest=Q.alphaCutoff!==void 0?Q.alphaCutoff:.5)),Q.normalTexture!==void 0&&i!==Kg&&(t.push(I.assignTexture(E,"normalMap",Q.normalTexture)),E.normalScale=new WA(1,1),Q.normalTexture.scale!==void 0)){let s=Q.normalTexture.scale;E.normalScale.set(s,s)}if(Q.occlusionTexture!==void 0&&i!==Kg&&(t.push(I.assignTexture(E,"aoMap",Q.occlusionTexture)),Q.occlusionTexture.strength!==void 0&&(E.aoMapIntensity=Q.occlusionTexture.strength)),Q.emissiveFactor!==void 0&&i!==Kg){let s=Q.emissiveFactor;E.emissive=new fA().setRGB(s[0],s[1],s[2],Cg)}return Q.emissiveTexture!==void 0&&i!==Kg&&t.push(I.assignTexture(E,"emissiveMap",Q.emissiveTexture,dI)),Promise.all(t).then(function(){let s=new i(E);return Q.name&&(s.name=Q.name),aC(s,Q),I.associations.set(s,{materials:A}),Q.extensions&&qB(C,s,Q),s})}createUniqueName(A){let I=SI.sanitizeNodeName(A||"");return I in this.nodeNamesUsed?I+"_"+ ++this.nodeNamesUsed[I]:(this.nodeNamesUsed[I]=0,I)}loadGeometries(A){let I=this,g=this.extensions,C=this.primitiveCache;function Q(E){return g[gI.KHR_DRACO_MESH_COMPRESSION].decodePrimitive(E,I).then(function(o){return Dh(o,E,I)})}let i=[];for(let E=0,o=A.length;E<o;E++){let t=A[E],e=LG(t),s=C[e];if(s)i.push(s.promise);else{let a;t.extensions&&t.extensions[gI.KHR_DRACO_MESH_COMPRESSION]?a=Q(t):a=Dh(new vI,t,I),C[e]={primitive:t,promise:a},i.push(a)}}return Promise.all(i)}loadMesh(A){let I=this,g=this.json,C=this.extensions,Q=g.meshes[A],i=Q.primitives,E=[];for(let o=0,t=i.length;o<t;o++){let e=i[o].material===void 0?fG(this.cache):this.getDependency("material",i[o].material);E.push(e)}return E.push(I.loadGeometries(i)),Promise.all(E).then(function(o){let t=o.slice(0,o.length-1),e=o[o.length-1],s=[];for(let n=0,c=e.length;n<c;n++){let w=e[n],h=i[n],r,k=t[n];if(h.mode===Lg.TRIANGLES||h.mode===Lg.TRIANGLE_STRIP||h.mode===Lg.TRIANGLE_FAN||h.mode===void 0)r=Q.isSkinnedMesh===!0?new Zi(w,k):new OI(w,k),r.isSkinnedMesh===!0&&r.normalizeSkinWeights(),h.mode===Lg.TRIANGLE_STRIP?r.geometry=Ma(r.geometry,hE):h.mode===Lg.TRIANGLE_FAN&&(r.geometry=Ma(r.geometry,pQ));else if(h.mode===Lg.LINES)r=new Wi(w,k);else if(h.mode===Lg.LINE_STRIP)r=new MB(w,k);else if(h.mode===Lg.LINE_LOOP)r=new ji(w,k);else if(h.mode===Lg.POINTS)r=new Vi(w,k);else throw new Error("THREE.GLTFLoader: Primitive mode unsupported: "+h.mode);Object.keys(r.geometry.morphAttributes).length>0&&qG(r,Q),r.name=I.createUniqueName(Q.name||"mesh_"+A),aC(r,Q),h.extensions&&qB(C,r,h),I.assignFinalMaterial(r),s.push(r)}for(let n=0,c=s.length;n<c;n++)I.associations.set(s[n],{meshes:A,primitives:n});if(s.length===1)return Q.extensions&&qB(C,s[0],Q),s[0];let a=new Mg;Q.extensions&&qB(C,a,Q),I.associations.set(a,{meshes:A});for(let n=0,c=s.length;n<c;n++)a.add(s[n]);return a})}loadCamera(A){let I,g=this.json.cameras[A],C=g[g.type];if(!C){console.warn("THREE.GLTFLoader: Missing camera parameters.");return}return g.type==="perspective"?I=new $I($C.radToDeg(C.yfov),C.aspectRatio||1,C.znear||1,C.zfar||2e6):g.type==="orthographic"&&(I=new uC(-C.xmag,C.xmag,C.ymag,-C.ymag,C.znear,C.zfar)),g.name&&(I.name=this.createUniqueName(g.name)),aC(I,g),Promise.resolve(I)}loadSkin(A){let I=this.json.skins[A],g=[];for(let C=0,Q=I.joints.length;C<Q;C++)g.push(this._loadNodeShallow(I.joints[C]));return I.inverseBindMatrices!==void 0?g.push(this.getDependency("accessor",I.inverseBindMatrices)):g.push(null),Promise.all(g).then(function(C){let Q=C.pop(),i=C,E=[],o=[];for(let t=0,e=i.length;t<e;t++){let s=i[t];if(s){E.push(s);let a=new YA;Q!==null&&a.fromArray(Q.array,t*16),o.push(a)}else console.warn('THREE.GLTFLoader: Joint "%s" could not be found.',I.joints[t])}return new Pi(E,o)})}loadAnimation(A){let I=this.json,g=this,C=I.animations[A],Q=C.name?C.name:"animation_"+A,i=[],E=[],o=[],t=[],e=[];for(let s=0,a=C.channels.length;s<a;s++){let n=C.channels[s],c=C.samplers[n.sampler],w=n.target,h=w.node,r=C.parameters!==void 0?C.parameters[c.input]:c.input,k=C.parameters!==void 0?C.parameters[c.output]:c.output;w.node!==void 0&&(i.push(this.getDependency("node",h)),E.push(this.getDependency("accessor",r)),o.push(this.getDependency("accessor",k)),t.push(c),e.push(w))}return Promise.all([Promise.all(i),Promise.all(E),Promise.all(o),Promise.all(t),Promise.all(e)]).then(function(s){let a=s[0],n=s[1],c=s[2],w=s[3],h=s[4],r=[];for(let l=0,S=a.length;l<S;l++){let U=a[l],N=n[l],p=c[l],d=w[l],M=h[l];if(U===void 0)continue;U.updateMatrix&&U.updateMatrix();let G=g._createAnimationTracks(U,N,p,d,M);if(G)for(let u=0;u<G.length;u++)r.push(G[u])}let k=new dC(Q,void 0,r);return aC(k,C),k})}createNodeMesh(A){let I=this.json,g=this,C=I.nodes[A];return C.mesh===void 0?null:g.getDependency("mesh",C.mesh).then(function(Q){let i=g._getNodeRef(g.meshCache,C.mesh,Q);return C.weights!==void 0&&i.traverse(function(E){if(E.isMesh)for(let o=0,t=C.weights.length;o<t;o++)E.morphTargetInfluences[o]=C.weights[o]}),i})}loadNode(A){let I=this.json,g=this,C=I.nodes[A],Q=g._loadNodeShallow(A),i=[],E=C.children||[];for(let t=0,e=E.length;t<e;t++)i.push(g.getDependency("node",E[t]));let o=C.skin===void 0?Promise.resolve(null):g.getDependency("skin",C.skin);return Promise.all([Q,Promise.all(i),o]).then(function(t){let e=t[0],s=t[1],a=t[2];a!==null&&e.traverse(function(n){n.isSkinnedMesh&&n.bind(a,HG)});for(let n=0,c=s.length;n<c;n++)e.add(s[n]);return e})}_loadNodeShallow(A){let I=this.json,g=this.extensions,C=this;if(this.nodeCache[A]!==void 0)return this.nodeCache[A];let Q=I.nodes[A],i=Q.name?C.createUniqueName(Q.name):"",E=[],o=C._invokeOne(function(t){return t.createNodeMesh&&t.createNodeMesh(A)});return o&&E.push(o),Q.camera!==void 0&&E.push(C.getDependency("camera",Q.camera).then(function(t){return C._getNodeRef(C.cameraCache,Q.camera,t)})),C._invokeAll(function(t){return t.createNodeAttachment&&t.createNodeAttachment(A)}).forEach(function(t){E.push(t)}),this.nodeCache[A]=Promise.all(E).then(function(t){let e;if(Q.isBone===!0?e=new cQ:t.length>1?e=new Mg:t.length===1?e=t[0]:e=new FI,e!==t[0])for(let s=0,a=t.length;s<a;s++)e.add(t[s]);if(Q.name&&(e.userData.name=Q.name,e.name=i),aC(e,Q),Q.extensions&&qB(g,e,Q),Q.matrix!==void 0){let s=new YA;s.fromArray(Q.matrix),e.applyMatrix4(s)}else Q.translation!==void 0&&e.position.fromArray(Q.translation),Q.rotation!==void 0&&e.quaternion.fromArray(Q.rotation),Q.scale!==void 0&&e.scale.fromArray(Q.scale);if(!C.associations.has(e))C.associations.set(e,{});else if(Q.mesh!==void 0&&C.meshCache.refs[Q.mesh]>1){let s=C.associations.get(e);C.associations.set(e,{...s})}return C.associations.get(e).nodes=A,e}),this.nodeCache[A]}loadScene(A){let I=this.extensions,g=this.json.scenes[A],C=this,Q=new Mg;g.name&&(Q.name=C.createUniqueName(g.name)),aC(Q,g),g.extensions&&qB(I,Q,g);let i=g.nodes||[],E=[];for(let o=0,t=i.length;o<t;o++)E.push(C.getDependency("node",i[o]));return Promise.all(E).then(function(o){for(let e=0,s=o.length;e<s;e++)Q.add(o[e]);let t=e=>{let s=new Map;for(let[a,n]of C.associations)(a instanceof hg||a instanceof ZI)&&s.set(a,n);return e.traverse(a=>{let n=C.associations.get(a);n!=null&&s.set(a,n)}),s};return C.associations=t(Q),Q})}_createAnimationTracks(A,I,g,C,Q){let i=[],E=A.name?A.name:A.uuid,o=[];AB[Q.path]===AB.weights?A.traverse(function(a){a.morphTargetInfluences&&o.push(a.name?a.name:a.uuid)}):o.push(E);let t;switch(AB[Q.path]){case AB.weights:t=QC;break;case AB.rotation:t=iC;break;case AB.translation:case AB.scale:t=EC;break;default:switch(g.itemSize){case 1:t=QC;break;case 2:case 3:default:t=EC;break}break}let e=C.interpolation!==void 0?uG[C.interpolation]:SB,s=this._getArrayFromAccessor(g);for(let a=0,n=o.length;a<n;a++){let c=new t(o[a]+"."+AB[Q.path],I.array,s,e);C.interpolation==="CUBICSPLINE"&&this._createCubicSplineTrackInterpolant(c),i.push(c)}return i}_getArrayFromAccessor(A){let I=A.array;if(A.normalized){let g=za(I.constructor),C=new Float32Array(I.length);for(let Q=0,i=I.length;Q<i;Q++)C[Q]=I[Q]*g;I=C}return I}_createCubicSplineTrackInterpolant(A){A.createInterpolant=function(g){let C=this instanceof iC?Va:ne;return new C(this.times,this.values,this.getValueSize()/3,g)},A.createInterpolant.isInterpolantFactoryMethodGLTFCubicSpline=!0}};function TG(B,A,I){let g=A.attributes,C=new sg;if(g.POSITION!==void 0){let E=I.json.accessors[g.POSITION],o=E.min,t=E.max;if(o!==void 0&&t!==void 0){if(C.set(new f(o[0],o[1],o[2]),new f(t[0],t[1],t[2])),E.normalized){let e=za(YQ[E.componentType]);C.min.multiplyScalar(e),C.max.multiplyScalar(e)}}else{console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.");return}}else return;let Q=A.targets;if(Q!==void 0){let E=new f,o=new f;for(let t=0,e=Q.length;t<e;t++){let s=Q[t];if(s.POSITION!==void 0){let a=I.json.accessors[s.POSITION],n=a.min,c=a.max;if(n!==void 0&&c!==void 0){if(o.setX(Math.max(Math.abs(n[0]),Math.abs(c[0]))),o.setY(Math.max(Math.abs(n[1]),Math.abs(c[1]))),o.setZ(Math.max(Math.abs(n[2]),Math.abs(c[2]))),a.normalized){let w=za(YQ[a.componentType]);o.multiplyScalar(w)}E.max(o)}else console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.")}}C.expandByVector(E)}B.boundingBox=C;let i=new Dg;C.getCenter(i.center),i.radius=C.min.distanceTo(C.max)/2,B.boundingSphere=i}function Dh(B,A,I){let g=A.attributes,C=[];function Q(i,E){return I.getDependency("accessor",i).then(function(o){B.setAttribute(E,o)})}for(let i in g){let E=Xa[i]||i.toLowerCase();E in B.attributes||C.push(Q(g[i],E))}if(A.indices!==void 0&&!B.index){let i=I.getDependency("accessor",A.indices).then(function(E){B.setIndex(E)});C.push(i)}return QI.workingColorSpace!==Cg&&"COLOR_0"in g&&console.warn(`THREE.GLTFLoader: Converting vertex colors from "srgb-linear" to "${QI.workingColorSpace}" not supported.`),aC(B,A),TG(B,A,I),Promise.all(C).then(function(){return A.targets!==void 0?YG(B,A.targets,I):B})}
export {ee as WebGLRenderer,DQ as Scene,fA as Color,uC as OrthographicCamera,BE as HemisphereLight,zC as DirectionalLight,FC as MeshStandardMaterial,jC as BoxGeometry,yQ as CylinderGeometry,GQ as ConeGeometry,AE as SphereGeometry,$i as IcosahedronGeometry,UB as TorusGeometry,OI as Mesh,Kg as MeshBasicMaterial,Mg as Group,f as Vector3,YA as Matrix4,MI as Quaternion,rg as Euler,kB as InstancedMesh,XC as PlaneGeometry,Xi as CanvasTexture,ae as GLTFLoader,tE as AnimationMixer,dC as AnimationClip,sg as Box3,dI as SRGBColorSpace,eE as PCFShadowMap,$C as MathUtils};
export {vI as BufferGeometry,yI as Float32BufferAttribute};
