# Button

**Introduction:**
Buttons are type of Widgets,
used to Trigger a Callback which do something fancy.

**Parameters:**
AddCallback takes a `std::function<void()>` argument.
See [CWidgets::AddCallback](https://github.com/otvv/fgui/wiki/AddCallback)


Setting up a Callback

```C++
void btn_callback() 
{
	std::cout << "Callback Triggered" << std::endl;
}
```
Now we can create a Button with our Callback:
```C++
std::shared_ptr<FGUI::CButton> Button;
Button = std::make_shared<FGUI::CButton>();

buildrPattern.Widget(Button).Title("Example Button").Font("Tahoma", 13, true).
Callback(btn_callback).SpawnIn(Container);
```
Learn more about Builder Pattern [here](https://github.com/otvv/fgui/wiki/Container#example).
After adding this Button into your menu, whenever you click the button it will call the function we created above.

**RESULT:** `Callback Triggered`

***

### What's next?
Next you will learn about the [CheckBox](https://github.com/otvv/fgui/wiki/Checkbox) Widget.