#!/usr/bin/env python3
"""Cuentas de verificación de las resoluciones de contenido.py (electrostática y circuitos, después magnetismo)."""
import numpy as np
from math import *
k=8.9875e9; e0=8.854e-12; mu=4*pi*1e-7; e=1.6e-19; me=9.1e-31
def E(q,rq,p):
    r=np.array(p,float)-np.array(rq,float); return k*q*r/np.linalg.norm(r)**3
def V(q,rq,p): return k*q/np.linalg.norm(np.array(p,float)-np.array(rq,float))
pr=lambda *a: print(*a)
pr('--P1 libre2020', E(50e-6,(3,0,0),(3,2,0))+E(-30e-6,(0,2,0),(3,2,0)))
Er=E(20e-6,(2,0,0),(2,3,0))+E(30e-6,(0,3,0),(2,3,0)); pr('--P1 regular2020',Er,np.linalg.norm(Er))
E0=E(20e-6,(0,3,0),(0,0,0))+E(-40e-6,(0,0,2),(0,0,0)); pr('--1p2025',E0,np.linalg.norm(E0),V(20e-6,(0,3,0),(3,0,0))+V(-40e-6,(0,0,2),(3,0,0)))
F=-40e-6*E(20e-6,(0,0,2),(3,2,2)); pr('--2023 F12',F,np.linalg.norm(F))
F21=-20e-6*E(30e-6,(3,3,0),(0,0,0)); pr('--2022 F21',F21,np.linalg.norm(F21),'U',k*(-20e-6)*30e-6/sqrt(18))
Eq=E(-50e-6,(0,0,0),(0,2,0))+np.array([1e5,0,0]); pr('--V1T2P2',Eq,np.linalg.norm(Eq),'W', -50e-6*(-1e5*2))
pr('--2022P2 q',-0.02*9.8/1e4)
# capacitors
C0=e0*20e-4/2e-3; pr('--cap libre',C0,C0*20,3.5*C0,C0*20/(3.5*C0))
C0=e0*200e-4/1e-3; pr('--V1T2P3',C0,C0*20,3.5*C0,3.5*C0*20,0.5*3.5*C0*400)
C=e0*100e-4/3e-3; dV=100e-12/C; pr('--1p2025 P2',C,dV,sqrt(2*e*dV/1.67e-27))
# wire
L=pi*(0.5e-3)**2*15/17.24e-9; pr('--cable',L,15*(1+0.00393*130))
A=pi*(0.05e-3)**2; Lw=0.5/8890/A; R20=17.2e-9*Lw/A; pr('--alambre500g',Lw,R20,R20*(1+0.00393*80))
# RC
pr('--RC2025',1.2*exp(-60/250),'2023',1.2*exp(-0.5/250))
C=7500e-6; t1=300*C; pr('--2022P4 tau',t1,C*30*(1-exp(-4/t1)),'Qmax',C*30,'t50 R2',200*C*log(2),'t50 R1R2',t1*log(2))
for nm,E_,R1,C,R2,R3 in [('09v1',18,4.7e3,4800e-6,3.9e3,2e3),('09v4',12,5e3,5000e-6,4e3,2e3)]:
    ta=R1*C; Vc=E_*(1-exp(-3/ta)); tb=(R2+R3)*C
    pr('--',nm,'tau1',ta,'V3',Vc,'Q3',C*Vc,'tau2',tb,'t80',tb*log(5),'I(3)',Vc/(R2+R3)*exp(-3/tb))
ta=1e4*5000e-6; Vc=20*(1-exp(-2/ta)); pr('--09v2',ta,Vc,Vc*5000e-6,Vc/1e4*exp(-1/ta))
# Kirchhoff
pr('--5A*4ohm 5h',25*4*5*3600)
VA=(-110/0.5+120/30.5)/(1/0.5+1/30.5+1/100); pr('--2026P1 closed VA',VA,(-110-VA)/0.5,(120-VA)/30.5,VA/100,'open',(120+110)/31)
V=(6/38-12/27+8/33.571)/(1/38+1/27+1/(15*20/35+25)); pr('--09v3',V,(6-V)/38,(-12-V)/27,(V-8)/(15*20/35+25))
Rp=14*16/30; I=40/(16+Rp); Vab=I*Rp; i16=Vab/16*0.5; pr('--2014',I,Vab,(Vab/16*8)**2/16)
Rx=250*400/175; Req=1/(1/575+1/(250+Rx)); pr('--wheat',Rx,Req,220**2/Req*7200)
pr('--V1T2P4',10+20*40/60,20/(10+80/3*0.5) )

# ---------------- magnetismo ----------------
mu=4*pi*1e-7; e=1.6e-19; me=9.1e-31
def Bw(I,pos,dirv,p):
    # infinite wire through pos along dirv
    d=np.array(dirv,float); d/=np.linalg.norm(d); r=np.array(p,float)-np.array(pos,float); r=r-np.dot(r,d)*d
    return mu*I/(2*pi)*np.cross(d,r)/np.dot(r,r)
pr=print
B=Bw(3,(0,0,0),(0,0,-1),(-1,0,0))+Bw(5,(2,0,0),(0,0,1),(-1,0,0)); pr('cel var',B)
B=Bw(3,(0,0,0),(0,0,-1),(0,-1,0))+Bw(5,(0,2,0),(0,0,1),(0,-1,0)); pr('2025P1',B)
B=Bw(10,(0.03,0,0),(0,0,1),(0,0,0))+Bw(5,(0,-0.01,0),(0,0,-1),(0,0,0)); pr('2023P5',B,np.linalg.norm(B))
pr('2023P5b',Bw(10,(0.03,0,0),(0,0,1),(0,0,0))+Bw(5,(0.015,0,0),(0,0,-1),(0,0,0)))
B=Bw(5,(0,0,0),(-1,0,0),(2,0,2))+Bw(3,(0,0,0),(0,1,0),(2,0,2)); pr('09v4P1',B,np.linalg.norm(B))
# 09 P1: wires out of page at (0,0) and (0,-0.1); P at (0.1,0)
B=Bw(25,(0,0,0),(0,0,1),(0.1,0,0))+Bw(25,(0,-0.1,0),(0,0,1),(0.1,0,0)); F=e*np.cross([0,0,1.5e6],B); pr('09P1',B,F,np.linalg.norm(F),'F/l',mu*625/(2*pi*0.1))
pr('2025P4b',mu*70/(2*pi*0.4),'x',4/17)
pr('09v2 x', 0.4*6/10)
I=4e-6*15/60; pr('carga gira',I,mu*I/(2*0.2))
n=2000; H=n*2; pr('solenoides',H,mu*H,500*H,mu*501*H)
# particles
v=sqrt(2*350*e/me); pr('v350',v,'E for 0.2T',v*0.2,'2023 B=2: F',e*v*2,'r',me*v/(e*2))
pr('09P2 E',2e5*0.4,'r',me*2e5/(e*0.4))
pr('pablo P2 r',6e-8*2e7/(4e-6*2.5),'t/4',pi*6e-8/(2*4e-6*2.5),pi*6e-8/(2*4e-6*7.5))
pr('isotopos F',e*5e5*0.85,'r1',30e-27*5e5/(e*0.85),'r2',40e-27*5e5/(e*0.85))
r1=30e-27*5e5/(e*0.85); r2=40e-27*5e5/(e*0.85); pr('sep',2*r1+2*r2+0.01)
# Faraday
pr('2025P3 eps',100*pi*0.04*(8*10+5),'I',100*pi*0.04*85/5)
A=0.06*0.04; pr('2026P5',1.2*A,1.2*A/5e-3,1.2*A/5e-3/0.1)
pr('2014V',pi*0.01*0.1,pi*0.01*0.1/2)
pr('espira 20cm',1.5*0.2*4,1.5*0.2*4/2,1.5*0.6*0.2)
pr('barras',3*0.13*20)
B0=mu*3000*20; pr('anillo',B0,B0*pi*0.03**2,B0*pi*0.03**2*50*pi)
# torque etc
r=0.02/(2*pi); A=pi*r*r; pr('2025P5 mu',0.017*A,0.017*A*0.8)
pr('2026P4 F',10*0.06*0.8,'mu',10*A,'tau 30/60', 0.024*0.8*sin(radians(30)),0.024*0.8*cos(radians(30)))
pr('regular mu',100*2*pi*0.09,100*2*pi*0.09*1.5)
pr('Z',15*0.2*2.5*sin(radians(45)), 15*0.2*sqrt(2)*2.5)
pr('espira colgada I',30/5,'B',0.5/(6*0.1),'T',0.1*9.8,0.1*9.8+0.5)
pr('tangente',mu*78/(2*pi*0.001),mu*78/(2*0.001),mu*78/(2*pi*0.001)+mu*78/(2*0.001))
pr('3 cond',2e-7*(3/0.5+5/0.5+5/1.0),2e-7*15/1.0,2e-7*25/0.5)
pr('pablo03 B1',mu*100/(2*pi*0.3))
# AC
w=2*pi*50; pr('XL',w*0.05,220/(w*0.05),'XC',1/(w*100e-6),220*w*100e-6)
