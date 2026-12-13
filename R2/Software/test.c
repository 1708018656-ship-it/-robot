#include "logic.h"
#include <assert.h>
#include <stdio.h>
int main(void){
 Ctrl c={0};
 Inputs s={0,600,5,5};
 begin(&c,JOG,0);c.left=270;
 for(int i=0;i<20;i++)step(&c,s);
 assert(c.state==IDLE && !c.left);
 begin(&c,FAN_TEST,0);step(&c,s);assert(c.fan);
 for(int i=1;i<500;i++)step(&c,s);
 assert(!c.fan && c.state==IDLE);
 begin(&c,FORWARD,1);
 for(int i=0;i<25;i++)step(&c,s);
 assert(c.fan&&c.left>0&&c.right>0);
 s.mm=329;step(&c,s);assert(c.state==TURN&&!c.fan&&!c.left);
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
 puts("PASS jog, fan, cruise, turn, guard latch, sonar loss, no ticks, direction, timeout");
}
