import java.util.*;
class Point { double x,y; Point(double x,double y){this.x=x;this.y=y;} double dist(Point p){ double dx=x-p.x, dy=y-p.y; return Math.hypot(dx,dy); } }
public class 03_tsp_heuristic {
    public static void main(String[] args){
        Random rnd = new Random();
        int n = args.length>0 ? Integer.parseInt(args[0]) : 10;
        Point[] pts = new Point[n];
        for(int i=0;i<n;i++) pts[i]=new Point(rnd.nextDouble()*100, rnd.nextDouble()*100);
        boolean[] vis = new boolean[n]; int cur=0; vis[0]=true; List<Integer> tour = new ArrayList<>(); tour.add(0);
        for(int k=1;k<n;k++){
            int next=-1; double best=Double.MAX_VALUE;
            for(int j=0;j<n;j++) if(!vis[j]){
                double d = pts[cur].dist(pts[j]);
                if(d < best){ best=d; next=j; }
            }
            vis[next]=true; tour.add(next); cur=next;
        }
        // return to start
        tour.add(0);
        double len=0;
        for(int i=0;i<tour.size()-1;i++) len += pts[tour.get(i)].dist(pts[tour.get(i+1)]);
        System.out.println("Tour: " + tour);
        System.out.printf("Length: %.3f\n", len);
    }
}
