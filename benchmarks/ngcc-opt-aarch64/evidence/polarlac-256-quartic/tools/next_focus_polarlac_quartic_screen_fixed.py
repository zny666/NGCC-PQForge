"""Fresh quartic screen adapter with matching function pointer types."""
import next_focus_polarlac_quartic_screen as screen
from next_pair import C
screen.L=C/"focus-polarlac-quartic-r210"
old='''            for(unsigned j=0;j<1024;j++)
                (kind?(side?con_poly_mul_ntt:ref_con_poly_mul_ntt):(side?mq_poly_pointwise_mul:ref_mq_poly_pointwise_mul))(out,a,b);'''
new='''            for(unsigned j=0;j<1024;j++) {
                if(kind)(side?con_poly_mul_ntt:ref_con_poly_mul_ntt)(out,a,b);
                else(side?mq_poly_pointwise_mul:ref_mq_poly_pointwise_mul)(out,a,b);
            }'''
assert screen.TIMING.count(old)==1
screen.TIMING=screen.TIMING.replace(old,new)
if __name__=="__main__":
    screen.main()
