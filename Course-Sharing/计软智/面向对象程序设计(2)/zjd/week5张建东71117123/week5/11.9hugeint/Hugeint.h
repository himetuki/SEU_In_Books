#ifndef HUGEINT_H
#define HUGEINT_H
#include <iostream>
#include <string>
using namespace std;

class HugeInt{
   friend ostream &operator<<(ostream &, const HugeInt &);
public:
   static const int lens = 30;
   int getLength() const;
   HugeInt(int = 0);
   HugeInt(const string &);
   HugeInt operator + (const HugeInt &) const;
   HugeInt operator + (int) const;
   HugeInt operator + (const string &) const;

   bool operator == (const HugeInt &)  const;
   bool operator != (const HugeInt &) const;
   bool operator <  (const HugeInt &) const;

   bool operator <= (const HugeInt &) const;
   bool operator >  (const HugeInt &) const;

   bool operator >=   (const HugeInt &) const;
   HugeInt operator - (const HugeInt &) const;
   HugeInt operator * (const HugeInt &) const;
   HugeInt operator / (const HugeInt &) const;
private:
   short dig[lens];
   bool negative;
};

#endif
