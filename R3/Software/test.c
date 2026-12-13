#include "logic.h"
#include <assert.h>
#include <stdio.h>
int main(void){
 Ctrl c={0};
 Inputs s={0,600,5,5};
 begin(&c,BRUSH_TEST,0);step(&c,s);assert(c.brush&&!c.fan);
 s.danger=1;step(&c,s);assert(!c.brush&&c.state==FAULT);s.danger=0;
 begin(&c,BRUSH_TEST,0);for(int i=0;i<200;i++)step(&c,s);assert(!c.brush&&c.state==IDLE);
 begin(&c,JOG,0);c.left=270;
 for(int i=0;i<20;i++)step(&c,s);
 assert(c.state==IDLE && !c.left);
 begin(&c,FAN_TEST,0);step(&c,s);assert(c.fan);
 for(int i=1;i<500;i++)step(&c,s);
 assert(!c.fan && c.state==IDLE);
 begin(&c,FORWARD,1);
 for(int i=0;i<25;i++)step(&c,s);
 assert(c.fan&&c.left>0&&c.right>0);
 assert(!c.brush);for(int i=0;i<45;i++)step(&c,s);assert(c.brush);
 s.mm=329;step(&c,s);assert(c.state==TURN&&!c.brush&&!c.fan&&!c.left);
 s.mm=500;s.dr=-5;
 for(int i=0;i<20;i++)step(&c,s);
 assert(c.left>0&&c.right<0);
 while(c.state==TURN)step(&c,s);
 assert(c.state==FORWARD);
 s.danger=1;step(&c,s);assert(c.err==GUARD&&!c.left&&!c.fan);
 s.danger=0;step(&c,s);assert(c.state==FAULT);
 begin(&c,FORWARD,0);s.mm=0;step(&c,s);assert(c.err==SONAR);
 s=(Inputs){0,700,0,0};begin(&c,FORWARD,0);
 for(int i=0;i<60;i++)step(&c,s);
 assert(c.err==NO_TICKS);
 s.dr=-5;s.dl=5;begin(&c,FORWARD,0);
 for(int i=0;i<30;i++)step(&c,s);
 assert(c.err==WRONG_SIGN);
 s.dr=5;begin(&c,FORWARD,0);
 for(int i=0;i<6001;i++)step(&c,s);
 assert(c.err==TIME_LIMIT&&!c.fan&&!c.left);
 begin(&c,FORWARD,2);s=(Inputs){0,500,5,5};
 for(int i=0;i<90;i++)step(&c,s);
 assert(c.fan&&!c.brush);
 s.danger=1;step(&c,s);assert(!c.left&&!c.right&&!c.fan&&!c.brush);
 begin(&c,FORWARD,1);s=(Inputs){0,500,20,20};
 for(int i=0;i<21;i++)step(&c,s);
 assert(c.err==OVERSPEED&&!c.left&&!c.fan&&!c.brush);
 begin(&c,FORWARD,1);s=(Inputs){0,250,5,-5};
 for(int i=0;i<1200;i++)step(&c,s);
 assert(c.err==BLOCKED&&!c.left&&!c.fan);
 begin(&c,FORWARD,0);s=(Inputs){0,250,1,-1};
 for(int i=0;i<410;i++)step(&c,s);
 assert(c.err==TURN_STUCK&&!c.left&&!c.right);
 begin(&c,FORWARD,0);s=(Inputs){0,500,5,0};
 for(int i=0;i<60;i++)step(&c,s);
 assert(c.err==NO_TICKS&&!c.left&&!c.right);
 /* Inject a trip at every point during 2 seconds of each mode. */
 for(int m=0;m<3;m++)for(int n=0;n<200;n++){
  begin(&c,FORWARD,m);s=(Inputs){0,600,5,5};
  for(int i=0;i<n;i++)step(&c,s);
  s.danger=1;step(&c,s);
  assert(c.state==FAULT&&!c.left&&!c.right&&!c.fan&&!c.brush);
  s.danger=0;step(&c,s);assert(c.state==FAULT);
 }
 puts("PASS 600 guard injections, suction-only, overspeed, blocked loop, turn timeout, single lost encoder");
 puts("PASS brushes, jog, fan, cruise, turn, guard latch, sonar loss, no ticks, direction, timeout");
}
