#include <cstdint>
#include "lob/Order_book.h"
#include "lob/Order.h"
#include <cassert>
#include "lob/Stop_order_book.h"
#include "lob/Stop_limit.h"

Order Make(uint64_t id, Side s, uint64_t px, uint32_t q)
{
    Order o;
    o.id = id;
    o.side = s;
    o.type = OrderType::Limit;
    o.priceTicks = px;
    o.quantity = q;
    o.timestamp = id;
    return o;
}

void TestPartialFill()
{
    OrderBook book;
    book.Add(Make(1, Side::Buy, 100, 10));

    assert(book.Add(Make(2, Side::Sell, 100, 4)) == 0);
    assert(book.Add(Make(3, Side::Sell, 100, 10)) == 4);
    assert(book.Cancel(1) == false);
    assert(book.Cancel(3) == true);
}

void TestStopTrigger()
{
    OrderBook book;
    StopOrderBook stops(book);

    book.Add(Make(1, Side::Sell, 105, 10));
    stops.AddStopOrder(StopLimit{900001, Side::Buy, 110,105,5, false});
    stops.AddStopOrder(StopLimit{900002, Side::Buy, 130, 120, 5, false});

    stops.CheckTriggers();
    assert(book.GetFills().size() == 0u);

    book.Add(Make(2, Side::Buy, 105, 4));        
    assert(book.GetFills().size() == 1u);

    stops.CheckTriggers();                      
    assert(book.GetFills().size() == 2u);          
    assert(book.GetFills()[1].incomingOrder_Id == 900001);
    assert(book.GetFills()[1].quantity == 5);

    assert(book.GetFills().size() == 2u); 
}

int main()
{
    OrderBook book;
    TestPartialFill();
    book.Add(Make(1,Side::Buy, 100,10));

    assert(book.Cancel(1)== true);
    assert(book.Cancel(1)==false);

    assert(book.Add(Make(2,Side::Sell, 100,10)) == 10);
    TestStopTrigger();
}