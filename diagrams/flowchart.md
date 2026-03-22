# Flowchart: Sorted Squared Growth Trends

Start
  |
  v
Receive sorted input array
  |
  v
Create result array of same size
  |
  v
Set left pointer to start
Set right pointer to end
Set position pointer to end of result
  |
  v
Compare square of left value and square of right value
  |
  +--> If left square is larger:
  |        place it at result[position]
  |        move left pointer right
  |
  +--> Else:
           place right square at result[position]
           move right pointer left
  |
  v
Move position left
  |
  v
Repeat until left > right
  |
  v
Return result array
  |
  v
End