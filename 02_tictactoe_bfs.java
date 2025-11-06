import java.util.*;
public class 02_tictactoe_bfs {
    static class Node { String board; char player; List<String> path; Node(String b, char p, List<String> path){ this.board=b; this.player=p; this.path=path; } }
    static boolean win(String b, char p){
        int[][] L={{0,1,2},{3,4,5},{6,7,8},{0,3,6},{1,4,7},{2,5,8},{0,4,8},{2,4,6}};
        for(int[] t:L){ if(b.charAt(t[0])==p && b.charAt(t[1])==p && b.charAt(t[2])==p) return true; }
        return false;
    }
    static List<String> bfsWin(String start, char toWin){
        Queue<Node> q = new LinkedList<>();
        q.add(new Node(start, 'X', new ArrayList<>(List.of(start))));
        while(!q.isEmpty()){
            Node n = q.poll();
            if(win(n.board, toWin)) return n.path;
            char next = (n.player=='X') ? 'O' : 'X';
            for(int i=0;i<9;i++){
                if(n.board.charAt(i)=='.'){
                    String nb = n.board.substring(0,i)+next+n.board.substring(i+1);
                    List<String> np = new ArrayList<>(n.path); np.add(nb);
                    q.add(new Node(nb, next, np));
                }
            }
        }
        return null;
    }
    public static void main(String[] args){
        // '.' empty, 'X' and 'O'
        String start = "........."; // empty board
        if(args.length>0) start = args[0];
        List<String> path = bfsWin(start, 'X');
        if(path==null) System.out.println("No winning sequence found (BFS) for X from this state.");
        else { System.out.println("Winning path found:"); for(String s: path) { System.out.println(s); } }
    }
}
