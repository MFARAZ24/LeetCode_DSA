class AuthenticationManager:

    def __init__(self, timeToLive: int):
        self.current = {}
        self.timeToLive = timeToLive

    def generate(self, tokenId: str, currentTime: int) -> None:
        if tokenId not in self.current:
            self.current[tokenId] = currentTime + self.timeToLive
        

    def renew(self, tokenId: str, currentTime: int) -> None:
        if tokenId in self.current and self.current[tokenId]>currentTime:
            self.current[tokenId] = currentTime + self.timeToLive
        

    def countUnexpiredTokens(self, currentTime: int) -> int:
        count = 0
        for i in self.current.values():
            if i>currentTime:
                count = count +1
        return count
                
        


# Your AuthenticationManager object will be instantiated and called as such:
# obj = AuthenticationManager(timeToLive)
# obj.generate(tokenId,currentTime)
# obj.renew(tokenId,currentTime)
# param_3 = obj.countUnexpiredTokens(currentTime)