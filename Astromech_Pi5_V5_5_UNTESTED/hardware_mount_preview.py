"""Nominal stock screw and dock cutaways for assembly illustration."""
import build123d as bd
from cad import model
from astromech_v5_5 import box, cylinder, chassis, stand, labeled

@model
def stock_screw_cutaway():
    x,y=39,24.5
    # Keep right half of the real boss, floor and annular seat, to reveal the access bore.
    retained=box(5,10,14,x+2.5,y,0)
    boss=chassis().shape & retained
    board=(box(9,9,1.6,x,y,14)-cylinder(1.4,1.6,x,y,14)) & box(5,9,2,x+2.5,y,13.9)
    spacer=(cylinder(2.6,6,x,y,15.6)-cylinder(1.25,6,x,y,15.6)) & box(4,8,7,x+2,y,15)
    screw=cylinder(2.5,2.5,x,y,10.5)+cylinder(1.25,6,x,y,13)
    return bd.Compound(children=[labeled(boss,'Actual printed boss, 1 mm seat, 6 mm bore','#DCE1E0'),labeled(board,'Nominal Pi PCB cross-section, 1.6 mm','#3C7F59'),labeled(spacer,'Stock spacer envelope','#CDAA62'),labeled(screw,'User-measured 6 mm stock screw; assumed head envelope','#77838D')],label='Stock Pi screw cross-section | UNTESTED')

@model
def dock_screw_cutaway():
    x,y=28,-43
    crop=box(6,12,19,x+3,y,-12)
    dock=stand().shape & crop
    post=chassis().shape & crop
    insert=(cylinder(2.1,5,x,y,0)-cylinder(1.5,5,x,y,0)) & crop
    # The nominal pilot is smaller than the insert; the cylinder represents a heat-set envelope.
    screw=cylinder(3,3.2,x,y,-10.3)+cylinder(1.5,12,x,y,-7.1)
    return bd.Compound(children=[labeled(dock,'Actual stand section, 4.9 mm counterbore','#243B43'),labeled(post-insert,'Actual chassis post section','#DCE1E0'),labeled(insert,'M3 x 5 insert envelope','#CDAA62'),labeled(screw,'M3 x 12 socket-head screw envelope','#77838D')],label='Stand screw cross-section | UNTESTED')

if __name__=='__main__':
    stock_screw_cutaway();dock_screw_cutaway()
